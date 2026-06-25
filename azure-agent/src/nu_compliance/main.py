import logging
from contextlib import asynccontextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, AsyncIterator

from fastapi import FastAPI

from nu_compliance.config import Settings, get_settings

logger = logging.getLogger(__name__)


@dataclass
class AppState:
    settings: Settings | None = None
    orchestrator: Any = None
    doc_intel_client: Any = None
    agent_registry: Any = None


app_state = AppState()


def _init_agents(settings: Settings) -> None:
    from azure.ai.agents import AgentsClient
    from azure.identity import DefaultAzureCredential

    from nu_compliance.agents.orchestrator import ComplianceOrchestrator
    from nu_compliance.agents.registry import AgentRegistry
    from nu_compliance.tools.mindestlohn_db import MindestlohnRepository

    credential = DefaultAzureCredential()
    client = AgentsClient(
        endpoint=settings.azure_ai_project_connection_string,
        credential=credential,
    )

    registry = AgentRegistry(client, settings)

    knowledge_path = Path(__file__).parent.parent.parent / "data" / "knowledge"
    agents = registry.register_all(knowledge_path)
    orchestrator_agent = registry.register_orchestrator()
    agents["orchestrator-agent"] = orchestrator_agent

    db_path = Path(__file__).parent.parent.parent / settings.mindestlohn_db_path
    mindestlohn_repo = MindestlohnRepository(db_path)

    seed_csv = db_path.parent / "seed_mindestlohn.csv"
    if seed_csv.exists():
        count = mindestlohn_repo.seed_from_csv(seed_csv)
        logger.info("Seeded %d mindestlohn records", count)

    app_state.orchestrator = ComplianceOrchestrator(client, agents, mindestlohn_repo)
    app_state.agent_registry = registry
    logger.info("Agents initialized successfully")


def _init_doc_intel(settings: Settings) -> None:
    if not settings.azure_document_intelligence_endpoint:
        logger.warning("Document Intelligence not configured, /upload-hr-auszug will be unavailable")
        return

    from nu_compliance.tools.document_intelligence import create_client

    app_state.doc_intel_client = create_client(
        endpoint=settings.azure_document_intelligence_endpoint,
        key=settings.azure_document_intelligence_key,
    )
    logger.info("Document Intelligence client initialized")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    app_state.settings = settings

    logging.basicConfig(level=getattr(logging, settings.log_level.upper()))

    from nu_compliance.observability.telemetry import setup_telemetry

    setup_telemetry(settings)

    try:
        _init_agents(settings)
    except Exception:
        logger.warning(
            "Agent initialization failed — running in degraded mode. "
            "Set AZURE_AI_PROJECT_CONNECTION_STRING to enable agents.",
            exc_info=True,
        )

    _init_doc_intel(settings)

    yield

    if app_state.agent_registry:
        app_state.agent_registry.cleanup()


def create_app() -> FastAPI:
    app = FastAPI(
        title="NU-Compliance-Agent",
        description="Compliance-Vorprüfung von Nachunternehmern für deutsche Bau-Generalunternehmen",
        version="0.1.0",
        lifespan=lifespan,
    )

    from nu_compliance.api.chat import router as chat_router
    from nu_compliance.api.health import router as health_router
    from nu_compliance.api.upload import router as upload_router

    app.include_router(health_router, tags=["Health"])
    app.include_router(chat_router, tags=["Chat"])
    app.include_router(upload_router, tags=["Upload"])

    return app


app = create_app()
