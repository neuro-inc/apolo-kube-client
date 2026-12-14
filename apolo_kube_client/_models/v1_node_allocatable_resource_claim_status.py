from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_node_allocatable_mapped_resources import V1NodeAllocatableMappedResources
from .v1_node_allocatable_overhead_resources import V1NodeAllocatableOverheadResources


__all__ = ("V1NodeAllocatableResourceClaimStatus",)


class V1NodeAllocatableResourceClaimStatus(BaseConfiguredModel):
    """NodeAllocatableResourceClaimStatus describes the status of node allocatable resources allocated via DRA."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.core.v1.NodeAllocatableResourceClaimStatus"
    )

    containers: Annotated[
        list[str],
        Field(
            description="""Containers lists the names of all containers in this pod that reference the claim.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    mapping: Annotated[
        list[V1NodeAllocatableMappedResources],
        Field(
            description="""Mapping contains allocations through devices mapped in the device spec's `nodeAllocatableResources[...].mapping` field. This is used by kubelet for pod level and container-level cgroup enforcement.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    overhead: Annotated[
        list[V1NodeAllocatableOverheadResources],
        Field(
            description="""Overhead contains allocations through devices mapped in the device spec's `nodeAllocatableResources[...].overhead` field. This is used by kubelet for pod level and container-level cgroup enforcement.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    resource_claim_name: Annotated[
        str,
        Field(
            alias="resourceClaimName",
            description="""ResourceClaimName is the resource claim referenced by the pod that resulted in this node allocatable resource allocation.""",
        ),
    ]
