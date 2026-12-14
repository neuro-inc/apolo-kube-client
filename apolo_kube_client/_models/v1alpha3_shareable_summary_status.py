from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_shareable_capacity_status import V1alpha3ShareableCapacityStatus


__all__ = ("V1alpha3ShareableSummaryStatus",)


class V1alpha3ShareableSummaryStatus(BaseConfiguredModel):
    """ShareableSummaryStatus reports aggregate capacity for a pool that contains devices with AllowMultipleAllocations."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.ShareableSummaryStatus"
    )

    capacity: Annotated[
        list[V1alpha3ShareableCapacityStatus],
        Field(
            description="""Capacity reports aggregate total, consumed, and available amounts per shareable capacity key across the pool.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    fully_available_devices: Annotated[
        int,
        Field(
            alias="fullyAvailableDevices",
            description="""FullyAvailableDevices is the number of shareable devices with no capacity consumed.""",
        ),
    ]

    partially_available_devices: Annotated[
        int,
        Field(
            alias="partiallyAvailableDevices",
            description="""PartiallyAvailableDevices is the number of shareable devices with some but not all capacity consumed.""",
        ),
    ]
