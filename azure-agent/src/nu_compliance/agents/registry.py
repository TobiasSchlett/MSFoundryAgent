import json
import logging
from pathlib import Path
from typing import Any

from azure.ai.agents import AgentsClient
from azure.ai.agents.models import (
    BingGroundingTool,
    FileSearchTool,
    FunctionTool,
    ToolSet,
    VectorStore,
)

from nu_compliance.config import Settings

logger = logging.getLogger(__name__)

PROMPTS_DIR = Path(__file__).parent / "prompts"

AGENT_DEFINITIONS: list[dict[str, Any]] = [
    {
        "name": "handelsregister-agent",
        "prompt_file": "handelsregister.txt",
        "tools": ["bing_grounding"],
        "vector_stores": [],
    },
    {
        "name": "handwerksrecht-agent",
        "prompt_file": "handwerksrecht.txt",
        "tools": ["bing_grounding"],
        "vector_stores": [],
    },
    {
        "name": "sozialkasse-agent",
        "prompt_file": "sozialkasse.txt",
        "tools": ["file_search"],
        "vector_stores": ["tarifvertraege"],
    },
    {
        "name": "berufsgenossenschaft-agent",
        "prompt_file": "berufsgenossenschaft.txt",
        "tools": ["bing_grounding"],
        "vector_stores": [],
    },
    {
        "name": "mindestlohn-agent",
        "prompt_file": "mindestlohn.txt",
        "tools": ["bing_grounding", "get_mindestlohn"],
        "vector_stores": [],
    },
    {
        "name": "auslandsbezug-agent",
        "prompt_file": "auslandsbezug.txt",
        "tools": ["bing_grounding"],
        "vector_stores": [],
    },
    {
        "name": "bescheinigungen-agent",
        "prompt_file": "bescheinigungen.txt",
        "tools": ["file_search"],
        "vector_stores": ["compliance_vorlagen"],
    },
]

MINDESTLOHN_TOOL_DEFINITION = {
    "type": "function",
    "function": {
        "name": "get_mindestlohn",
        "description": (
            "Ermittelt den geltenden Mindestlohn für ein Gewerk aus der Datenbank. "
            "Gibt AEntG-Branchen-Mindestlöhne (falls vorhanden) und den aktuellen MiLoG zurück. "
            "€-Beträge dürfen AUSSCHLIESSLICH aus diesem Tool stammen."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "gewerk": {
                    "type": "string",
                    "description": "Das Gewerk, z.B. 'Dachdeckerhandwerk', 'Bauhauptgewerbe', 'Maler- und Lackiererhandwerk'",
                },
                "stichtag": {
                    "type": "string",
                    "description": "Stichtag im Format YYYY-MM-DD. Optional, default = heute.",
                },
            },
            "required": ["gewerk"],
        },
    },
}


def _load_prompt(filename: str) -> str:
    return (PROMPTS_DIR / filename).read_text(encoding="utf-8")


class AgentRegistry:
    def __init__(self, client: AgentsClient, settings: Settings) -> None:
        self.client = client
        self.settings = settings
        self.agents: dict[str, Any] = {}
        self.vector_stores: dict[str, VectorStore] = {}

    def create_vector_store(self, name: str, file_paths: list[Path]) -> VectorStore:
        if name in self.vector_stores:
            return self.vector_stores[name]

        file_ids: list[str] = []
        for path in file_paths:
            with open(path, "rb") as f:
                uploaded = self.client.upload_file(file=f, purpose="agents")
                file_ids.append(uploaded.id)

        vs = self.client.create_vector_store(name=name, file_ids=file_ids)
        logger.info("Created vector store '%s' with %d files", name, len(file_ids))
        self.vector_stores[name] = vs
        return vs

    def _build_toolset(self, agent_def: dict[str, Any]) -> ToolSet:
        toolset = ToolSet()

        for tool_name in agent_def["tools"]:
            if tool_name == "bing_grounding":
                connection = self.client.connections.get(self.settings.bing_connection_name)
                toolset.definitions.append(BingGroundingTool(connection_id=connection.id))
            elif tool_name == "file_search":
                toolset.definitions.append(FileSearchTool())
            elif tool_name == "get_mindestlohn":
                toolset.definitions.append(
                    FunctionTool(functions=[MINDESTLOHN_TOOL_DEFINITION])
                )

        return toolset

    def register_agent(self, agent_def: dict[str, Any]) -> Any:
        name = agent_def["name"]
        prompt = _load_prompt(agent_def["prompt_file"])
        toolset = self._build_toolset(agent_def)

        tool_resources = {}
        if agent_def["vector_stores"]:
            vs_ids = []
            for vs_name in agent_def["vector_stores"]:
                if vs_name in self.vector_stores:
                    vs_ids.append(self.vector_stores[vs_name].id)
            if vs_ids:
                tool_resources["file_search"] = {"vector_store_ids": vs_ids}

        agent = self.client.create_agent(
            model=self.settings.azure_openai_deployment,
            name=name,
            instructions=prompt,
            tools=toolset.definitions,
            tool_resources=tool_resources if tool_resources else None,
        )
        self.agents[name] = agent
        logger.info("Registered agent '%s' (id=%s)", name, agent.id)
        return agent

    def register_all(self, knowledge_base_path: Path) -> dict[str, Any]:
        vs_file_map: dict[str, list[Path]] = {
            "tarifvertraege": list((knowledge_base_path / "tarifvertraege").glob("*")),
            "compliance_vorlagen": list(
                (knowledge_base_path / "compliance_vorlagen").glob("*")
            ),
        }
        for vs_name, files in vs_file_map.items():
            if files:
                self.create_vector_store(vs_name, files)

        for agent_def in AGENT_DEFINITIONS:
            self.register_agent(agent_def)

        return self.agents

    def register_orchestrator(self) -> Any:
        prompt = _load_prompt("orchestrator.txt")

        sub_agent_ids = [agent.id for agent in self.agents.values()]

        agent = self.client.create_agent(
            model=self.settings.azure_openai_deployment,
            name="orchestrator-agent",
            instructions=prompt,
        )
        self.agents["orchestrator-agent"] = agent
        logger.info(
            "Registered orchestrator (id=%s) with %d sub-agents",
            agent.id,
            len(sub_agent_ids),
        )
        return agent

    def get_agent(self, name: str) -> Any:
        return self.agents.get(name)

    def cleanup(self) -> None:
        for name, agent in self.agents.items():
            try:
                self.client.delete_agent(agent.id)
                logger.info("Deleted agent '%s'", name)
            except Exception:
                logger.warning("Failed to delete agent '%s'", name, exc_info=True)
        self.agents.clear()

        for name, vs in self.vector_stores.items():
            try:
                self.client.delete_vector_store(vs.id)
                logger.info("Deleted vector store '%s'", name)
            except Exception:
                logger.warning("Failed to delete vector store '%s'", name, exc_info=True)
        self.vector_stores.clear()
