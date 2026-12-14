from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3PartitionTypeStatus",)


class V1alpha3PartitionTypeStatus(BaseConfiguredModel):
    """PartitionTypeStatus reports allocatability for a single partition type, identified by the value of a grouping attribute."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.PartitionTypeStatus"
    )

    allocatable: Annotated[
        int,
        Field(
            description="""Allocatable is the number of additional devices of this partition type that could still be allocated given current shared-counter consumption."""
        ),
    ]

    attribute: Annotated[
        str,
        Field(
            description="""Attribute is the fully qualified name of the device attribute whose value groups this entry. It is the PartitionTypeAttribute declared by the devices' own slice, or the default named in the request when their slice declares none."""
        ),
    ]

    total: Annotated[
        int,
        Field(
            description="""Total is the number of devices of this partition type in the pool."""
        ),
    ]

    type: Annotated[
        str,
        Field(
            description="""Type is the partition type value (e.g. "Full" or "Half")."""
        ),
    ]
