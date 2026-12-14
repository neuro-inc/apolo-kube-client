from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel
from .v1alpha3_gang_scheduling_policy import V1alpha3GangSchedulingPolicy


__all__ = ("V1alpha3PodGroupSchedulingPolicy",)


class V1alpha3PodGroupSchedulingPolicy(BaseConfiguredModel):
    """PodGroupSchedulingPolicy defines the scheduling configuration for a PodGroup. Exactly one policy must be set. The policy is chosen at creation time by setting either the Basic or Gang field. The PodGroup may not change policy after creation. Fields within chosen policy may be updated after creation when their individual fields allow it."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.PodGroupSchedulingPolicy"
    )

    basic: Annotated[
        JsonType,
        Field(
            description="""basic specifies that the pods in this group should be scheduled using standard Kubernetes scheduling behavior. Setting this field at group creation time opts this group to basic scheduling; this field cannot be changed afterward.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    gang: Annotated[
        V1alpha3GangSchedulingPolicy | None,
        Field(
            description="""gang specifies that the pods in this group should be scheduled using all-or-nothing semantics. Setting this field at group creation time opts this group to gang scheduling; this field cannot be set or unset afterward. The minCount field within Gang scheduling policy remains mutable after group creation.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
