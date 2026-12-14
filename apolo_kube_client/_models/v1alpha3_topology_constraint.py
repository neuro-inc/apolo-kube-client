from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3TopologyConstraint",)


class V1alpha3TopologyConstraint(BaseConfiguredModel):
    """TopologyConstraint defines a topology constraint for a PodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.TopologyConstraint"
    )

    key: Annotated[
        str,
        Field(
            description='''key specifies the key of the node label representing the topology domain. All pods within the PodGroup must be colocated within the same domain instance. Different PodGroups can land on different domain instances even if they derive from the same PodGroupTemplate. Examples: "topology.kubernetes.io/rack"'''
        ),
    ]
