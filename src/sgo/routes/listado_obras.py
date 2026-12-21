from ...utils.router_factory import GenericRouterFactory
from ..schemas import (
    ListadoObrasDocument,
    ListadoObrasFullFilter,
    ListadoObrasLiteFilter,
)
from ..services import (
    ListadoObrasService,
    ListadoObrasServiceDependency,
)

factory = GenericRouterFactory(
    service_dependency=ListadoObrasService,
    report_schema=ListadoObrasDocument,
    full_filter_schema=ListadoObrasFullFilter,  # Usa limit/offset
    lite_filter_schema=ListadoObrasLiteFilter,  # No usa limit/offset
    prefix="/listadoObras",
)

listado_obras_router = factory.get_router()