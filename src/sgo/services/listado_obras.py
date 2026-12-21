__all__ = ["ListadoObrasService", "ListadoObrasServiceDependency"]

from dataclasses import dataclass
from typing import Annotated, List

import pandas as pd
from fastapi import Depends, HTTPException
from fastapi.responses import StreamingResponse

from ...config import logger
from ...utils import (
    BaseService,
    RouteReturnSchema,
    sync_validated_to_repository,
    validate_and_extract_data_from_list,
)
from ..repositories import ListadoObrasRepositoryDependency
from ..schemas import (
    ListadoObrasDocument,
    ListadoObrasFullFilter,
    ListadoObrasLiteFilter,
    ListadoObrasReport,
)


@dataclass
# -------------------------------------------------
class ListadoObrasService(
    BaseService[
        ListadoObrasReport,
        ListadoObrasDocument,
        ListadoObrasFullFilter,
        ListadoObrasLiteFilter,
    ]
):
    repository: ListadoObrasRepositoryDependency

    def __post_init__(self) -> None:
        # Como usamos @dataclass, el __init__ se genera solo.
        # Usamos __post_init__ para pasarle los datos a la clase base.
        super().__init__(
            repository=self.repository,
            filter_schema=ListadoObrasFullFilter,  # <--- LE DECIMOS QUIÉN ES 'F'
        )

    # -------------------------------------------------
    async def add_many(
        self, data: List[ListadoObrasReport]
    ) -> RouteReturnSchema:
        try:
            # 1. Validar usando la funcion generica; el campo de
            # identidad de la fila es cod_obra (snapshots del SGO).
            validation_result = validate_and_extract_data_from_list(
                data_list=data,
                model=ListadoObrasReport,
                field_id=["cod_obra", "obra"],
            )

            if not validation_result.validated:
                detail_msg = "No se encontraron registros validos para procesar."
                if validation_result.errors:
                    detail_msg += f" Errores detectados: {validation_result.errors[:2]}"
                raise HTTPException(status_code=400, detail=detail_msg)

            # 2. Snapshot completo: el 'Exportar Completo' del SGO trae
            # TODAS las obras, asi que se reemplaza la coleccion entera
            # (delete_filter=None -> delete_all) para no duplicar filas.
            return await sync_validated_to_repository(
                repository=self.repository,
                validation=validation_result,
                delete_filter=None,
                title="Sincronizacion SGO Listado de Obras",
                label="Listado de Obras",
                logger=logger,
            )

        except HTTPException:
            raise
        except Exception as e:
            self._handle_error("Error durante el proceso de add_many", e)

    # -------------------------------------------------
    async def export(
        self, params: ListadoObrasLiteFilter
    ) -> StreamingResponse:
        # 1. Convertimos los filtros livianos a filtros completos
        search_params = ListadoObrasFullFilter(
            query_filter=params.query_filter,
            cod_obra=params.cod_obra,
            contratista=params.contratista,
            localidad=params.localidad,
            estado=params.estado,
            limit=None,  # Para traer todo
        )

        # 2. Traemos los datos sin paginar
        data = await self.repository.find_with_filter_params(params=search_params)

        # 3. Usar el metodo de la clase base
        df = pd.DataFrame([d.model_dump(by_alias=True) for d in data])
        return self.export_to_excel(
            data_pairs=[(df, "SGO_Listado_Obras")],
            filename="reporte_listado_obras.xlsx",
        )


ListadoObrasServiceDependency = Annotated[ListadoObrasService, Depends()]