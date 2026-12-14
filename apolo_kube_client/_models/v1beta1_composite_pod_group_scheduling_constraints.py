from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1beta1_topology_constraint import V1beta1TopologyConstraint


__all__ = ("V1beta1CompositePodGroupSchedulingConstraints",)


class V1beta1CompositePodGroupSchedulingConstraints(BaseConfiguredModel):
    """CompositePodGroupSchedulingConstraints defines scheduling constraints (e.g. topology) for a CompositePodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1beta1.CompositePodGroupSchedulingConstraints"
    )

    topology: Annotated[
        list[V1beta1TopologyConstraint],
        Field(
            description="""topology defines the topology constraints for the composite pod group. Currently only a single topology constraint can be specified. This may change in the future.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
