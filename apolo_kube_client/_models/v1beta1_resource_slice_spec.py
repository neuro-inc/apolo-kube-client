from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_node_selector import V1NodeSelector
from .v1beta1_counter_set import V1beta1CounterSet
from .v1beta1_device import V1beta1Device
from .v1beta1_resource_pool import V1beta1ResourcePool


__all__ = ("V1beta1ResourceSliceSpec",)


class V1beta1ResourceSliceSpec(BaseConfiguredModel):
    """ResourceSliceSpec contains the information published by the driver in one ResourceSlice."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1beta1.ResourceSliceSpec"
    )

    all_nodes: Annotated[
        bool | None,
        Field(
            alias="allNodes",
            description="""AllNodes indicates that all nodes have access to the resources in the pool.

Exactly one of NodeName, NodeSelector, AllNodes, and PerDeviceNodeSelection must be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    devices: Annotated[
        list[V1beta1Device],
        Field(
            description="""Devices lists some or all of the devices in this pool.

Must not have more than 128 entries. If any device uses taints or consumes counters the limit is 64.

Only one of Devices and SharedCounters can be set in a ResourceSlice.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    driver: Annotated[
        str,
        Field(
            description="""Driver identifies the DRA driver providing the capacity information. A field selector can be used to list only ResourceSlice objects with a certain driver name.

Must be a DNS subdomain and should end with a DNS domain owned by the vendor of the driver. It should use only lower case characters. This field is immutable."""
        ),
    ]

    node_name: Annotated[
        str | None,
        Field(
            alias="nodeName",
            description="""NodeName identifies the node which provides the resources in this pool. A field selector can be used to list only ResourceSlice objects belonging to a certain node.

This field can be used to limit access from nodes to ResourceSlices with the same node name. It also indicates to autoscalers that adding new nodes of the same type as some old node might also make new resources available.

Exactly one of NodeName, NodeSelector, AllNodes, and PerDeviceNodeSelection must be set. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    node_selector: Annotated[
        V1NodeSelector | None,
        Field(
            alias="nodeSelector",
            description="""NodeSelector defines which nodes have access to the resources in the pool, when that pool is not limited to a single node.

Must use exactly one term.

Exactly one of NodeName, NodeSelector, AllNodes, and PerDeviceNodeSelection must be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    partition_type_attribute: Annotated[
        str | None,
        Field(
            alias="partitionTypeAttribute",
            description="""PartitionTypeAttribute names a string device attribute (by fully qualified name, e.g. "gpu.example.com/profile") whose value labels each device with its partition type, such as "Full" or "Half" for a MIG-style GPU.

When set, every partitionable device in the slice must carry the attribute and devices sharing a value must share the same ConsumesCounters cost.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    per_device_node_selection: Annotated[
        bool | None,
        Field(
            alias="perDeviceNodeSelection",
            description="""PerDeviceNodeSelection defines whether the access from nodes to resources in the pool is set on the ResourceSlice level or on each device. If it is set to true, every device defined the ResourceSlice must specify this individually.

Exactly one of NodeName, NodeSelector, AllNodes, and PerDeviceNodeSelection must be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    pool: Annotated[
        V1beta1ResourcePool,
        Field(
            description="""Pool describes the pool that this ResourceSlice belongs to."""
        ),
    ]

    shared_counters: Annotated[
        list[V1beta1CounterSet],
        Field(
            alias="sharedCounters",
            description="""SharedCounters defines a list of counter sets, each of which has a name and a list of counters available.

The names of the counter sets must be unique in the ResourcePool.

Only one of Devices and SharedCounters can be set in a ResourceSlice.

The maximum number of counter sets is 8.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    skip_node_operations: Annotated[
        list[str],
        Field(
            alias="skipNodeOperations",
            description="""SkipNodeOperations lists node-local resource operations (gRPC calls) that will be skipped for the devices in this slice when determining whether operations are necessary on the node. If all allocated devices for a driver in a claim skip an operation, that gRPC call will be skipped. Valid values are:

- "NodePrepareResources": NodePrepareResources gRPC calls are skipped. This
  value cannot be specified unless "NodeUnprepareResources" is also listed
  (or "*" is specified).
- "NodeUnprepareResources": NodeUnprepareResources gRPC calls are skipped. - "*": All node-local resource operations are skipped.

Other values may be added in the future. The kubelet must ignore unknown values.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
