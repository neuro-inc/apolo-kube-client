from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_topology_constraint import V1alpha3TopologyConstraint


__all__ = ("V1alpha3WorkloadPodGroupSchedulingConstraints",)


class V1alpha3WorkloadPodGroupSchedulingConstraints(BaseConfiguredModel):
    """WorkloadPodGroupSchedulingConstraints defines leaf-level scheduling constraints, such as topology."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadPodGroupSchedulingConstraints"
    )

    topology: Annotated[
        list[V1alpha3TopologyConstraint],
        Field(
            description="""topology specifies desired topological placements for all pods within the pod group. If unset, no topology placement is requested.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
