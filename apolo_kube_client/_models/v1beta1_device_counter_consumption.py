from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1beta1_counter import V1beta1Counter


__all__ = ("V1beta1DeviceCounterConsumption",)


class V1beta1DeviceCounterConsumption(BaseConfiguredModel):
    """DeviceCounterConsumption defines a set of counters that a device will consume from a CounterSet."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1beta1.DeviceCounterConsumption"
    )

    compatibility_groups: Annotated[
        list[str],
        Field(
            alias="compatibilityGroups",
            description="""CompatibilityGroups is a list of opaque group names for this counter set consumption.

Devices that consume counters from the same counter set may only be allocated at the same time ("co-allocated") if they all share at least one common group: the intersection of the CompatibilityGroups of all co-allocated devices on that counter set must be non-empty. Devices that consume from different counter sets are never compared via this field.

An unset field, an explicit nil, and an empty list are equivalent and mean "no groups": such a device is only co-allocatable with sibling devices on the same counter set that also have no groups, and is never co-allocatable with a device that declares one or more groups.

Group names are opaque and meaningful only within the publishing driver's pool.

The maximum number of groups is 2, and the names must be unique.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    counter_set: Annotated[
        str,
        Field(
            alias="counterSet",
            description="""CounterSet is the name of the set from which the counters defined will be consumed.""",
        ),
    ]

    counters: Annotated[
        dict[str, V1beta1Counter],
        Field(
            description="""Counters defines the counters that will be consumed by the device.

The maximum number of counters is 32."""
        ),
    ]
