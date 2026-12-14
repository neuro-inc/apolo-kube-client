from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_storage_health_condition import V1StorageHealthCondition


__all__ = ("V1StorageHealth",)


class V1StorageHealth(BaseConfiguredModel):
    """StorageHealth contains storage backend health reported by a CSI driver on a node."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.storage.v1.StorageHealth"

    health_conditions: Annotated[
        list[V1StorageHealthCondition],
        Field(
            alias="healthConditions",
            description="""healthConditions are the adverse storage backend conditions reported by the CSI driver. At most 16 conditions may be reported.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    name: Annotated[
        str,
        Field(
            description="""name is the CSI driver name, matching CSINodeDriver.name."""
        ),
    ]
