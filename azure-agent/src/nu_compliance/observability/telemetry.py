import logging

from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor

from nu_compliance.config import Settings

logger = logging.getLogger(__name__)


def setup_telemetry(settings: Settings) -> None:
    resource = Resource.create({
        "service.name": "nu-compliance-agent",
        "service.version": "0.1.0",
        "deployment.environment": settings.environment,
    })

    provider = TracerProvider(resource=resource)

    if settings.applicationinsights_connection_string:
        try:
            from azure.monitor.opentelemetry.exporter import AzureMonitorTraceExporter

            exporter = AzureMonitorTraceExporter(
                connection_string=settings.applicationinsights_connection_string,
            )
            provider.add_span_processor(SimpleSpanProcessor(exporter))
            logger.info("Azure Monitor trace exporter configured")
        except ImportError:
            logger.warning("azure-monitor-opentelemetry-exporter not installed, skipping")

    trace.set_tracer_provider(provider)
    logger.info("Telemetry initialized for environment '%s'", settings.environment)


def get_tracer(name: str = "nu_compliance") -> trace.Tracer:
    return trace.get_tracer(name)
