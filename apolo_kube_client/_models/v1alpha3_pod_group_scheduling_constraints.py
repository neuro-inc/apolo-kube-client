from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_topology_constraint import V1alpha3TopologyConstraint


__all__ = ("V1alpha3PodGroupSchedulingConstraints",)


class V1alpha3PodGroupSchedulingConstraints(BaseConfiguredModel):
    """PodGroupSchedulingConstraints defines scheduling constraints (e.g. topology) for a PodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.PodGroupSchedulingConstraints"
    )

    topology: Annotated[
        list[V1alpha3TopologyConstraint],
        Field(
            description="""topology defines the topology constraints for the pod group. Currently only a single topology constraint can be specified. This may change in the future.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
