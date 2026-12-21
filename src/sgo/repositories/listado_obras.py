__all__ = [
    "ListadoObrasRepositoryDependency",
    "ListadoObrasRepository",
]

from typing import Annotated

from fastapi import Depends

from ...config import BaseRepository
from ..schemas import ListadoObrasDocument


class ListadoObrasRepository(BaseRepository[ListadoObrasDocument]):
    collection_name = "sgo_listado_obras"
    model = ListadoObrasDocument


ListadoObrasRepositoryDependency = Annotated[
    ListadoObrasRepository, Depends()
]