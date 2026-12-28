from typing import Annotated, List

from fastapi import Depends

from ...auth.services import AuthorizationDependency
from ...utils.router_factory import GenericRouterFactory
from ..schemas import (  # El esquema de parámetros para el filtro
    HonorariosAgregado,
    HonorariosDocument,
    HonorariosFullFilter,
    HonorariosLiteFilter,
    HonorariosReport,
    HonorariosUpdate,
)
from ..services import HonorariosService, HonorariosServiceDependency

factory = GenericRouterFactory(
    service_dependency=HonorariosService,
    report_schema=HonorariosDocument,
    full_filter_schema=HonorariosFullFilter,  # Usa limit/offset
    lite_filter_schema=HonorariosLiteFilter,  # No usa limit/offset
    prefix="/honorarios",
)

honorarios_router = factory.get_router()


# -------------------------------------------------
@honorarios_router.get(
    "/agregados",
    name="Get Honorarios Agregados",
    response_model=List[HonorariosAgregado],
    description=(
        "Colección agregada por carátula (ejercicio, mes, fecha, "
        "nro_comprobante, tipo, cta_cte) + actividad/partida, con la "
        "suma de importes y retenciones y el conteo 'lineas'. Pensada "
        "para la grilla de la vista Slave: evita descargar la "
        "colección completa. Acepta los mismos filtros que el GET "
        "genérico (ejercicio, queryFilter); no aplica limit/offset."
    ),
)
async def get_honorarios_agregados(
    params: Annotated[HonorariosFullFilter, Depends()],
    service: HonorariosServiceDependency,
    security: AuthorizationDependency,
):
    security.is_admin_or_user_or_raise()
    return await service.get_agregados(params=params)


# -------------------------------------------------
@honorarios_router.get(
    "/comprobante/{nro_comprobante:path}",
    name="Get Lineas por Nro Comprobante",
    response_model=List[HonorariosDocument],
    description=(
        "Líneas COMPLETAS (sin agregar) de un comprobante, con el "
        "detalle de línea (cuit, nombre_completo, actividad, partida, "
        "importes, id). La usa el modal de edición de la vista Slave, "
        "ya que la grilla trabaja con /agregados. Usa :path para "
        "aceptar el nro completo '00000/aa'."
    ),
)
async def get_lineas_by_nro_comprobante(
    nro_comprobante: str,
    service: HonorariosServiceDependency,
    security: AuthorizationDependency,
):
    security.is_admin_or_user_or_raise()
    return await service.get_by_nro_comprobante(
        nro_comprobante=nro_comprobante
    )


# -------------------------------------------------
@honorarios_router.delete("/delete_many/{nro_comprobante:path}")
async def delete_many_by_nro_comprobante(
    nro_comprobante: str,
    service: HonorariosServiceDependency,
    security: AuthorizationDependency,
):
    security.is_admin_or_user_or_raise()
    return await service.delete_many_by_nro_comprobante(nro_comprobante=nro_comprobante)


# -------------------------------------------------
@honorarios_router.post("/add_many/{nro_comprobante:path}")
async def add_many_by_nro_comprobante(
    # Si el nro_comprobante del delete_filter (path) ya existe en la BD,
    # el servicio responde 409 para evitar duplicar el comprobante.
    nro_comprobante: str,
    payload: List[HonorariosReport],
    service: HonorariosServiceDependency,
    security: AuthorizationDependency,
):
    security.is_admin_or_user_or_raise()
    return await service.add_many_by_nro_comprobante(
        data=payload, delete_filter={"nro_comprobante": nro_comprobante}
    )


# -------------------------------------------------
@honorarios_router.put("/update_many/{nro_comprobante:path}")
async def update_many_by_nro_comprobante(
    # nro_comprobante de la path = valor ACTUAL (filtro); el payload puede
    # traer el nuevo nro_comprobante con el que se reemplazarán los documentos.
    nro_comprobante: str,
    payload: HonorariosUpdate,
    service: HonorariosServiceDependency,
    security: AuthorizationDependency,
):
    security.is_admin_or_user_or_raise()
    return await service.update_many_by_nro_comprobante(
        nro_comprobante=nro_comprobante, update_data=payload
    )


# -------------------------------------------------
@honorarios_router.get("/tiposComprobantes", response_model=List[str])
async def get_tipos_comprobantes(
    service: HonorariosServiceDependency,
):
    return await service.get_tipos_comprobantes()


# -------------------------------------------------
@honorarios_router.get("/ctasCtes", response_model=List[str])
async def get_ctas_ctes(
    service: HonorariosServiceDependency,
):
    return await service.get_ctas_ctes()
