from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_node_selector import V1NodeSelector
from .v1beta2_device_attribute import V1beta2DeviceAttribute
from .v1beta2_device_capacity import V1beta2DeviceCapacity
from .v1beta2_device_counter_consumption import V1beta2DeviceCounterConsumption
from .v1beta2_device_taint import V1beta2DeviceTaint
from .v1beta2_node_allocatable_resource import V1beta2NodeAllocatableResource


__all__ = ("V1beta2Device",)


class V1beta2Device(BaseConfiguredModel):
    """Device represents one individual hardware instance that can be selected based on its attributes. Besides the name, exactly one field must be set."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.resource.v1beta2.Device"

    all_nodes: Annotated[
        bool | None,
        Field(
            alias="allNodes",
            description="""AllNodes indicates that all nodes have access to the device.

Must only be set if Spec.PerDeviceNodeSelection is set to true. At most one of NodeName, NodeSelector and AllNodes can be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    allow_multiple_allocations: Annotated[
        bool | None,
        Field(
            alias="allowMultipleAllocations",
            description="""AllowMultipleAllocations marks whether the device is allowed to be allocated to multiple DeviceRequests.

If AllowMultipleAllocations is set to true, the device can be allocated more than once, and all of its capacity is consumable, regardless of whether the requestPolicy is defined or not.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    attributes: Annotated[
        dict[str, V1beta2DeviceAttribute],
        Field(
            description="""Attributes defines the set of attributes for this device. The name of each attribute must be unique in that set.

The maximum number of attributes and capacities combined is 32.""",
            exclude_if=lambda v: v == {},
        ),
        BeforeValidator(_collection_if_none("{}")),
    ] = {}

    binding_conditions: Annotated[
        list[str],
        Field(
            alias="bindingConditions",
            description="""BindingConditions defines the conditions for proceeding with binding. All of these conditions must be set in the per-device status conditions with a value of True to proceed with binding the pod to the node while scheduling the pod.

The maximum number of binding conditions is 4.

The conditions must be a valid condition type string.

This is a beta field and requires enabling the DRADeviceBindingConditions and DRAResourceClaimDeviceStatus feature gates.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    binding_failure_conditions: Annotated[
        list[str],
        Field(
            alias="bindingFailureConditions",
            description="""BindingFailureConditions defines the conditions for binding failure. They may be set in the per-device status conditions. If any is set to "True", a binding failure occurred.

The maximum number of binding failure conditions is 4.

The conditions must be a valid condition type string.

This is a beta field and requires enabling the DRADeviceBindingConditions and DRAResourceClaimDeviceStatus feature gates.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    binds_to_node: Annotated[
        bool | None,
        Field(
            alias="bindsToNode",
            description="""BindsToNode indicates if the usage of an allocation involving this device has to be limited to exactly the node that was chosen when allocating the claim. If set to true, the scheduler will set the ResourceClaim.Status.Allocation.NodeSelector to match the node where the allocation was made.

This is a beta field and requires enabling the DRADeviceBindingConditions and DRAResourceClaimDeviceStatus feature gates.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    capacity: Annotated[
        dict[str, V1beta2DeviceCapacity],
        Field(
            description="""Capacity defines the set of capacities for this device. The name of each capacity must be unique in that set.

The maximum number of attributes and capacities combined is 32.""",
            exclude_if=lambda v: v == {},
        ),
        BeforeValidator(_collection_if_none("{}")),
    ] = {}

    consumes_counters: Annotated[
        list[V1beta2DeviceCounterConsumption],
        Field(
            alias="consumesCounters",
            description="""ConsumesCounters defines a list of references to sharedCounters and the set of counters that the device will consume from those counter sets.

There can only be a single entry per counterSet.

The maximum number of device counter consumptions per device is 2.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    name: Annotated[
        str,
        Field(
            description="""Name is unique identifier among all devices managed by the driver in the pool. It must be a DNS label."""
        ),
    ]

    node_allocatable_resources: Annotated[
        dict[str, V1beta2NodeAllocatableResource],
        Field(
            alias="nodeAllocatableResources",
            description="""NodeAllocatableResources defines the mapping of node resources that are managed by the DRA driver exposing this device. This includes resources currently reported in v1.Node `status.allocatable` that are not extended resources (see https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#extended-resources). Examples include "cpu", "memory", "ephemeral-storage", and hugepages. In addition to standard requests made through the Pod `spec`, these resources can also be requested through claims and allocated by the DRA driver. For example, a CPU DRA driver might allocate exclusive CPUs or auxiliary node memory dependencies of an accelerator device. The keys of this map are the node-allocatable resource names (e.g., "cpu", "memory"). Extended resource names are not permitted as keys.""",
            exclude_if=lambda v: v == {},
        ),
        BeforeValidator(_collection_if_none("{}")),
    ] = {}

    node_name: Annotated[
        str | None,
        Field(
            alias="nodeName",
            description="""NodeName identifies the node where the device is available.

Must only be set if Spec.PerDeviceNodeSelection is set to true. At most one of NodeName, NodeSelector and AllNodes can be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    node_selector: Annotated[
        V1NodeSelector | None,
        Field(
            alias="nodeSelector",
            description="""NodeSelector defines the nodes where the device is available.

Must use exactly one term.

Must only be set if Spec.PerDeviceNodeSelection is set to true. At most one of NodeName, NodeSelector and AllNodes can be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    taints: Annotated[
        list[V1beta2DeviceTaint],
        Field(
            description="""If specified, these are the driver-defined taints.

The maximum number of taints is 16. If taints are set for any device in a ResourceSlice, then the maximum number of allowed devices per ResourceSlice is 64 instead of 128.

This is a beta field and requires enabling the DRADeviceTaints feature gate.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
