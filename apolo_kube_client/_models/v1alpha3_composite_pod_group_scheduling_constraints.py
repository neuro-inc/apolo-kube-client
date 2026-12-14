from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_topology_constraint import V1alpha3TopologyConstraint


__all__ = ("V1alpha3CompositePodGroupSchedulingConstraints",)


class V1alpha3CompositePodGroupSchedulingConstraints(BaseConfiguredModel):
    """CompositePodGroupSchedulingConstraints defines scheduling constraints (e.g. topology) for a CompositePodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.CompositePodGroupSchedulingConstraints"
    )

    topology: Annotated[
        list[V1alpha3TopologyConstraint],
        Field(
            description="""topology defines the topology constraints for the composite pod group. Currently only a single topology constraint can be specified. This may change in the future.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
