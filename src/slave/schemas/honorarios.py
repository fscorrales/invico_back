__all__ = [
    "HonorariosReport",
    "HonorariosDocument",
    "HonorariosAgregado",
    "HonorariosFullFilter",
    "HonorariosLiteFilter",
    "HonorariosUpdate",
]

from datetime import datetime, timezone
from typing import List, Optional

from pydantic import AliasChoices, BaseModel, Field
from pydantic_mongo import PydanticObjectId

from ...utils import BaseFilterParams, CamelModel


# -------------------------------------------------
class HonorariosReport(BaseModel):
    ejercicio: int
    mes: str
    fecha: datetime
    nro_comprobante: str
    tipo: str
    cta_cte: Optional[str] = None
    cuit: Optional[str] = None
    nombre_completo: str
    actividad: str
    partida: str
    importe_bruto: float
    iibb: float
    lp: float
    sellos: float
    seguro: float
    otras_retenciones: float
    anticipo: float
    descuento: float
    mutual: float
    embargo: float
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# -------------------------------------------------
class HonorariosDocument(HonorariosReport):
    id: PydanticObjectId = Field(validation_alias=AliasChoices("_id", "id"))


# -------------------------------------------------
class HonorariosAgregado(BaseModel):
    """Fila agregada de ``slave_honorarios`` para la grilla de la vista.

    La colección se agrupa por la **carátula** del comprobante
    (``ejercicio``, ``mes``, ``fecha``, ``nro_comprobante``, ``tipo``,
    ``cta_cte``) + ``actividad``/``partida``, sumando importes y
    retenciones. Así la vista reconstruye la grilla, el panel de
    detalle (por actividad/partida) y los totales de retenciones sin
    descargar la colección completa (que incluye los campos pesados
    ``nombre_completo``, ``cuit``, ``id`` y ``updated_at``).

    - ``lineas``: cantidad de documentos originales del grupo
      (auditoría). El modal de edición consulta las líneas REALES
      (con detalle) vía ``GET /comprobante/{nro_comprobante}``.
    """

    ejercicio: int
    mes: str
    fecha: datetime
    nro_comprobante: str
    tipo: str
    cta_cte: Optional[str] = None
    actividad: str
    partida: str
    iibb: float = 0.0
    lp: float = 0.0
    sellos: float = 0.0
    seguro: float = 0.0
    otras_retenciones: float = 0.0
    anticipo: float = 0.0
    descuento: float = 0.0
    mutual: float = 0.0
    embargo: float = 0.0
    importe_bruto: float = 0.0
    lineas: int = 0


# -------------------------------------------------
class HonorariosFullFilter(BaseFilterParams):
    ejercicio: Optional[str] = None


# Este se usa para el Excel y Borrar (Sin limit/offset)
# -------------------------------------------------
class HonorariosLiteFilter(CamelModel):
    query_filter: str = ""
    # ejercicio: Optional[str] = None
    # Aquí podrías añadir: incluir_detalles: bool = False


# -------------------------------------------------
class HonorariosBatchCreate(BaseModel):
    honorarios: List[HonorariosReport]


# -------------------------------------------------
class HonorariosUpdate(BaseModel):
    """Payload para actualizar en bloque todos los registros de un comprobante.

    El nro_comprobante de la path es el valor ACTUAL (se usa como filtro);
    si el payload incluye nro_comprobante, se interpreta como el NUEVO valor
    con el que se reemplazarán todos los documentos coincidentes. Si se omite
    (o viene null), se conserva el actual. updated_at lo asigna el servidor.
    Campos omitidos no se tocan en los documentos (actualización parcial).
    """

    nro_comprobante: Optional[str] = Field(default=None, min_length=1)
    ejercicio: Optional[int] = None
    mes: Optional[str] = None
    fecha: Optional[datetime] = None
    tipo: str
    cta_cte: Optional[str] = None
    partida: Optional[str] = None
