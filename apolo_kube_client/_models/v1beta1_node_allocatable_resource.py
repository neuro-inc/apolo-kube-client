from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _default_if_none
from .v1beta1_node_allocatable_mapping import V1beta1NodeAllocatableMapping
from .v1beta1_node_allocatable_overhead import V1beta1NodeAllocatableOverhead


__all__ = ("V1beta1NodeAllocatableResource",)


class V1beta1NodeAllocatableResource(BaseConfiguredModel):
    """NodeAllocatableResource defines the translation between the DRA device/capacity units requested to the corresponding quantity of the node allocatable resource. At least one of Mapping or Overhead must be specified. Not specifying either is an invalid configuration."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1beta1.NodeAllocatableResource"
    )

    mapping: Annotated[
        V1beta1NodeAllocatableMapping,
        Field(
            description="""Mapping is used when the device directly models a node allocatable resource like standard CPU or memory (e.g., with a CPU DRA driver). The calculated quantity is accounted for exactly once per claim instance on the node. To prevent node cgroup isolation friction, the scheduler explicitly blocks sharing mapped device claims across multiple pods.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1beta1NodeAllocatableMapping)),
    ] = V1beta1NodeAllocatableMapping()

    overhead: Annotated[
        V1beta1NodeAllocatableOverhead,
        Field(
            description="""Overhead contains fields for modeling auxiliary overhead incurred on node allocatable resources when allocating devices that are not themselves modeling a node allocatable resource (e.g., host memory overhead for GPUs). Sharing overhead-mapped claims across multiple pods is allowed. The node allocatable overhead is accounted for individually for each pod referencing the claim. Overhead is always subtracted from the node's allocatable capacity for the resource, even when mapping is specified for the same resource. Eg: If a device models memory capacity per socket as a consumable capacity pool via Mapping (with CapacityKey), any overhead specified for the same resource will be subtracted from the node's general allocatable capacity and not from the per-socket capacity pool in Mapping.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1beta1NodeAllocatableOverhead)),
    ] = V1beta1NodeAllocatableOverhead()
