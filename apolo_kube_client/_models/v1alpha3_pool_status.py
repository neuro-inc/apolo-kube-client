from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_partition_type_status import V1alpha3PartitionTypeStatus
from .v1alpha3_shareable_summary_status import V1alpha3ShareableSummaryStatus


__all__ = ("V1alpha3PoolStatus",)


class V1alpha3PoolStatus(BaseConfiguredModel):
    """PoolStatus contains status information for a single resource pool."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.resource.v1alpha3.PoolStatus"

    allocated_devices: Annotated[
        int | None,
        Field(
            alias="allocatedDevices",
            description="""AllocatedDevices is the number of devices currently allocated to claims. A value of 0 means no devices are allocated. May be unset when validationError is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    available_devices: Annotated[
        int | None,
        Field(
            alias="availableDevices",
            description="""AvailableDevices is the number of devices available for allocation. This equals TotalDevices - AllocatedDevices - UnavailableDevices. A value of 0 means no devices are currently available. May be unset when validationError is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    driver: Annotated[
        str,
        Field(
            description="""Driver is the DRA driver name for this pool. Must be a DNS subdomain (e.g., "gpu.example.com")."""
        ),
    ]

    generation: Annotated[
        int,
        Field(
            description="""Generation is the pool generation observed across all ResourceSlices in this pool. Only the latest generation is reported. During a generation rollout, if not all slices at the latest generation have been published, the pool is included with a validationError and device counts unset."""
        ),
    ]

    node_name: Annotated[
        str | None,
        Field(
            alias="nodeName",
            description="""NodeName is the node this pool is associated with. When omitted, the pool is not associated with a specific node. Must be a valid DNS subdomain name (RFC1123).""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    partition_summary: Annotated[
        list[V1alpha3PartitionTypeStatus],
        Field(
            alias="partitionSummary",
            description="""PartitionSummary reports allocatability per (attribute, partition type) for a partitionable pool that publishes SharedCounters. Each entry names the grouping attribute it was resolved from: the PartitionTypeAttribute declared by a device's own slice, or for devices whose slice declares none, the default named in the request. A pool that mixes partitions declared under different attributes reports each independently. When no slice declares an attribute and the request names no default, the pool reports no partition summary.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    pool_name: Annotated[
        str,
        Field(
            alias="poolName",
            description="""PoolName is the name of the pool. Must be a valid resource pool name (DNS subdomains separated by "/").""",
        ),
    ]

    resource_slice_count: Annotated[
        int | None,
        Field(
            alias="resourceSliceCount",
            description="""ResourceSliceCount is the number of ResourceSlices that make up this pool. May be unset when validationError is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    shareable_summary: Annotated[
        V1alpha3ShareableSummaryStatus | None,
        Field(
            alias="shareableSummary",
            description="""ShareableSummary reports aggregate capacity for a pool that contains devices with AllowMultipleAllocations. It is populated only when at least one device in the pool is shareable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    total_devices: Annotated[
        int | None,
        Field(
            alias="totalDevices",
            description="""TotalDevices is the total number of devices in the pool across all slices. A value of 0 means the pool has no devices. May be unset when validationError is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    unavailable_devices: Annotated[
        int | None,
        Field(
            alias="unavailableDevices",
            description="""UnavailableDevices is the number of devices that are not available due to taints or other conditions, but are not allocated. A value of 0 means all unallocated devices are available. May be unset when validationError is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    validation_error: Annotated[
        str | None,
        Field(
            alias="validationError",
            description="""ValidationError is set when the pool's data could not be fully validated (e.g., incomplete slice publication). When set, device count fields and ResourceSliceCount may be unset.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
