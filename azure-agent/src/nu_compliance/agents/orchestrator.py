import json
import logging
from datetime import date
from typing import Any

from azure.ai.agents import AgentsClient
from azure.ai.agents.models import (
    AgentThreadCreationOptions,
    MessageRole,
    RunStatus,
    SubmitToolOutputsAction,
)

from nu_compliance.tools.mindestlohn_db import MindestlohnRepository

logger = logging.getLogger(__name__)


class ComplianceOrchestrator:
    def __init__(
        self,
        client: AgentsClient,
        agents: dict[str, Any],
        mindestlohn_repo: MindestlohnRepository,
    ) -> None:
        self.client = client
        self.agents = agents
        self.mindestlohn_repo = mindestlohn_repo

    def _handle_tool_calls(self, thread_id: str, run: Any) -> Any:
        while run.status == RunStatus.REQUIRES_ACTION:
            action = run.required_action
            if not isinstance(action, SubmitToolOutputsAction):
                break

            tool_outputs = []
            for tool_call in action.submit_tool_outputs.tool_calls:
                if tool_call.function.name == "get_mindestlohn":
                    args = json.loads(tool_call.function.arguments)
                    stichtag = None
                    if "stichtag" in args:
                        stichtag = date.fromisoformat(args["stichtag"])
                    result = self.mindestlohn_repo.get_mindestlohn(
                        gewerk=args["gewerk"],
                        stichtag=stichtag,
                    )
                    tool_outputs.append({
                        "tool_call_id": tool_call.id,
                        "output": result.model_dump_json(),
                    })
                else:
                    tool_outputs.append({
                        "tool_call_id": tool_call.id,
                        "output": json.dumps({"error": f"Unknown tool: {tool_call.function.name}"}),
                    })

            run = self.client.submit_tool_outputs(
                thread_id=thread_id,
                run_id=run.id,
                tool_outputs=tool_outputs,
            )
            run = self._wait_for_run(thread_id, run.id)

        return run

    def _wait_for_run(self, thread_id: str, run_id: str) -> Any:
        import time

        while True:
            run = self.client.get_run(thread_id=thread_id, run_id=run_id)
            if run.status in (
                RunStatus.COMPLETED,
                RunStatus.FAILED,
                RunStatus.CANCELLED,
                RunStatus.REQUIRES_ACTION,
            ):
                return run
            time.sleep(1)

    def _run_agent(
        self,
        agent_name: str,
        user_message: str,
        thread_id: str | None = None,
    ) -> tuple[str, str]:
        agent = self.agents.get(agent_name)
        if agent is None:
            return f"Agent '{agent_name}' nicht registriert.", thread_id or ""

        if thread_id is None:
            thread = self.client.create_thread()
            thread_id = thread.id

        self.client.create_message(
            thread_id=thread_id,
            role=MessageRole.USER,
            content=user_message,
        )

        run = self.client.create_run(thread_id=thread_id, agent_id=agent.id)
        run = self._wait_for_run(thread_id, run.id)

        if run.status == RunStatus.REQUIRES_ACTION:
            run = self._handle_tool_calls(thread_id, run)

        if run.status == RunStatus.FAILED:
            logger.error("Agent '%s' run failed: %s", agent_name, run.last_error)
            return f"Agent '{agent_name}' fehlgeschlagen: {run.last_error}", thread_id

        messages = self.client.list_messages(thread_id=thread_id)
        for msg in messages.data:
            if msg.role == MessageRole.ASSISTANT:
                for content in msg.content:
                    if hasattr(content, "text"):
                        return content.text.value, thread_id

        return "Keine Antwort vom Agent erhalten.", thread_id

    def run_single_skill(self, skill_name: str, user_message: str) -> str:
        agent_name = f"{skill_name}-agent"
        response, _ = self._run_agent(agent_name, user_message)
        return response

    def run_full_check(
        self,
        firmenname: str,
        gewerk: str,
        sitz: str,
        hr_nummer: str | None = None,
        registergericht: str | None = None,
        auslandsbezug: bool = False,
        auslaendische_an: bool = False,
        hr_auszug_text: str | None = None,
    ) -> dict[str, str]:
        results: dict[str, str] = {}

        hr_query = f"Prüfe {firmenname}"
        if hr_nummer and registergericht:
            hr_query += f", {hr_nummer}, {registergericht}"
        hr_query += f", Sitz {sitz}"
        if hr_auszug_text:
            hr_query += f"\n\nHR-Auszug-Text:\n{hr_auszug_text}"

        response, _ = self._run_agent("handelsregister-agent", hr_query)
        results["handelsregister"] = response
        logger.info("Phase 2a: handelsregister done")

        hw_query = f"Eingetragene Tätigkeit basierend auf HR-Ergebnis, geplante Tätigkeit: {gewerk}"
        response, _ = self._run_agent("handwerksrecht-agent", hw_query)
        results["handwerksrecht"] = response
        logger.info("Phase 2b: handwerksrecht done")

        sk_query = f"Sozialkassenpflicht für Gewerk: {gewerk}"
        response, _ = self._run_agent("sozialkasse-agent", sk_query)
        results["sozialkasse"] = response
        logger.info("Phase 3a: sozialkasse done")

        bg_query = f"BG-Zuständigkeit für Gewerk: {gewerk}"
        response, _ = self._run_agent("berufsgenossenschaft-agent", bg_query)
        results["berufsgenossenschaft"] = response
        logger.info("Phase 3b: berufsgenossenschaft done")

        ml_query = f"Mindestlohn für Gewerk: {gewerk}"
        response, _ = self._run_agent("mindestlohn-agent", ml_query)
        results["mindestlohn"] = response
        logger.info("Phase 3c: mindestlohn done")

        if auslandsbezug or auslaendische_an:
            au_query = (
                f"NU: {firmenname}, Sitz: {sitz}, Gewerk: {gewerk}, "
                f"ausländische Arbeitnehmer: {'ja' if auslaendische_an else 'nein'}"
            )
            response, _ = self._run_agent("auslandsbezug-agent", au_query)
            results["auslandsbezug"] = response
            logger.info("Phase 3d: auslandsbezug done")
        else:
            results["auslandsbezug"] = "kein Auslandsbezug — keine zusätzlichen Pflichten"

        synthese_input = (
            f"Erstelle Bescheinigungsliste für {firmenname}, Gewerk {gewerk}, Sitz {sitz}.\n\n"
            f"Handelsregister-Ergebnis:\n{results['handelsregister']}\n\n"
            f"Handwerksrecht-Ergebnis:\n{results['handwerksrecht']}\n\n"
            f"Sozialkasse-Ergebnis:\n{results['sozialkasse']}\n\n"
            f"BG-Ergebnis:\n{results['berufsgenossenschaft']}\n\n"
            f"Mindestlohn-Ergebnis:\n{results['mindestlohn']}\n\n"
            f"Auslandsbezug-Ergebnis:\n{results['auslandsbezug']}"
        )
        response, _ = self._run_agent("bescheinigungen-agent", synthese_input)
        results["bescheinigungen"] = response
        logger.info("Phase 4: bescheinigungen done")

        return results
