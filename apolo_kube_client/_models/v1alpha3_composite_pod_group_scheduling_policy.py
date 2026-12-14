from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel
from .v1alpha3_composite_gang_scheduling_policy import (
    V1alpha3CompositeGangSchedulingPolicy,
)


__all__ = ("V1alpha3CompositePodGroupSchedulingPolicy",)


class V1alpha3CompositePodGroupSchedulingPolicy(BaseConfiguredModel):
    """CompositePodGroupSchedulingPolicy defines the scheduling configuration for a CompositePodGroup. Exactly one policy must be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.CompositePodGroupSchedulingPolicy"
    )

    basic: Annotated[
        JsonType,
        Field(
            description="""basic specifies that the groups of this composite group should be scheduled independently. This field is immutable.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    gang: Annotated[
        V1alpha3CompositeGangSchedulingPolicy | None,
        Field(
            description="""gang specifies that the groups of this composite group should be scheduled using all-or-nothing semantics.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
