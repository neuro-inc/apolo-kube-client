from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel
from .v1beta1_composite_gang_scheduling_policy import (
    V1beta1CompositeGangSchedulingPolicy,
)


__all__ = ("V1beta1CompositePodGroupSchedulingPolicy",)


class V1beta1CompositePodGroupSchedulingPolicy(BaseConfiguredModel):
    """CompositePodGroupSchedulingPolicy defines the scheduling configuration for a CompositePodGroup. Exactly one policy must be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1beta1.CompositePodGroupSchedulingPolicy"
    )

    basic: Annotated[
        JsonType,
        Field(
            description="""basic specifies that the groups of this composite group should be scheduled independently. This field is immutable.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    gang: Annotated[
        V1beta1CompositeGangSchedulingPolicy | None,
        Field(
            description="""gang specifies that the groups of this composite group should be scheduled using all-or-nothing semantics.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
