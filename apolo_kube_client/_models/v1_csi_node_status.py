from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_storage_health import V1StorageHealth


__all__ = ("V1CSINodeStatus",)


class V1CSINodeStatus(BaseConfiguredModel):
    """CSINodeStatus contains health and status information for storage on a node."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.storage.v1.CSINodeStatus"

    storage_health: Annotated[
        list[V1StorageHealth],
        Field(
            alias="storageHealth",
            description="""storageHealth contains backend health reports for CSI drivers registered on the node.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
