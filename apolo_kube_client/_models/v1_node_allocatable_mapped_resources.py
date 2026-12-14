from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1NodeAllocatableMappedResources",)


class V1NodeAllocatableMappedResources(BaseConfiguredModel):
    """NodeAllocatableMappedResources describes mapped node allocatable resource allocations."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.core.v1.NodeAllocatableMappedResources"
    )

    name: Annotated[
        str,
        Field(description="""Name is the name of the resource (e.g., cpu, memory)."""),
    ]

    quantity: Annotated[
        str,
        Field(
            description="""Quantity is the total node allocatable resource capacity allocated for the claim. This claim's allocated devices is shared by all the containers referencing the claim. Kubelet adds this value to both requests and limits at the pod-level cgroup, and to limits at the container-level cgroup for each container referencing the claim."""
        ),
    ]
