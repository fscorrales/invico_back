__all__ = [
    "ListadoObrasReport",
    "ListadoObrasDocument",
    "ListadoObrasFullFilter",
    "ListadoObrasLiteFilter",
]

from typing import Optional

from pydantic import AliasChoices, BaseModel, Field
from pydantic_mongo import PydanticObjectId

from ...utils import BaseFilterParams, CamelModel


# -------------------------------------------------
class ListadoObrasReport(BaseModel):
    """Fila del reporte 'Listado de Obras' que exporta el SGO.

    El snapshot completo de obras (botón 'Exportar Completo') se valida
    contra este modelo. Solo ``cod_obra`` es obligatorio: identifica la
    fila para el resumen de errores y evita descartar el resto del
    registro si el sistema trae alguna columna vacía.
    """

    cod_obra: str
    obra: Optional[str] = None
    cod_contrato: Optional[str] = None
    tipo_obra: Optional[str] = None
    localidad: Optional[str] = None
    contratista: Optional[str] = None
    representante: Optional[str] = None
    operatoria: Optional[str] = None
    iniciador: Optional[str] = None
    estado: Optional[str] = None
    mes_basico_obra: Optional[str] = None
    mes_basico_contrato: Optional[str] = None
    q_rubros: Optional[str] = None
    id_inspector: Optional[str] = None
    monto: Optional[float] = None
    monto_total: Optional[float] = None
    avance_fis_real: Optional[float] = None
    avance_fciero_real: Optional[float] = None
    avance_fis_est: Optional[float] = None
    avance_fciero_est: Optional[float] = None
    monto_certificado: Optional[float] = None
    monto_certificado_obra: Optional[float] = None
    monto_pagado: Optional[float] = None
    monto_redeterminado: Optional[float] = None
    anticipo_acum: Optional[float] = None
    porc_anticipo: Optional[float] = None
    fdo_reparo_acum: Optional[float] = None
    desc_fdo_reparo_acum: Optional[float] = None
    plazo_est_dias: Optional[str] = None
    plazo_ampl_est_dias: Optional[str] = None
    nro_ultimo_certif: Optional[str] = None
    nro_ultimo_certif_bc: Optional[str] = None
    nro_ultima_rederterminacion: Optional[str] = None
    nro_ultima_medicion: Optional[str] = None
    cant_anticipo: Optional[str] = None
    cant_certif_anticipo: Optional[str] = None
    mes_obra_certif: Optional[str] = None
    mes_ultimo_basico: Optional[str] = None
    mes_ultima_medicion: Optional[str] = None
    fecha_inicio: Optional[str] = None
    fecha_contrato: Optional[str] = None
    fecha_fin: Optional[str] = None
    fecha_fin_est: Optional[str] = None
    fecha_fin_ampl_est: Optional[str] = None
    fecha_ultimo_certif: Optional[str] = None


# -------------------------------------------------
class ListadoObrasDocument(ListadoObrasReport):
    id: PydanticObjectId = Field(validation_alias=AliasChoices("_id", "id"))


# Este se usa para la tabla (UI)
# -------------------------------------------------
class ListadoObrasFullFilter(BaseFilterParams):
    cod_obra: Optional[str] = None
    contratista: Optional[str] = None
    localidad: Optional[str] = None
    estado: Optional[str] = None


# Este se usa para el Excel y Borrar (Sin limit/offset)
# -------------------------------------------------
class ListadoObrasLiteFilter(CamelModel):
    query_filter: str = ""
    cod_obra: Optional[str] = None
    contratista: Optional[str] = None
    localidad: Optional[str] = None
    estado: Optional[str] = None