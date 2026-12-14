from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel
from .utils import _default_if_none
from .v1alpha3_workload_pod_group_gang_scheduling_policy import (
    V1alpha3WorkloadPodGroupGangSchedulingPolicy,
)


__all__ = ("V1alpha3WorkloadPodGroupSchedulingPolicy",)


class V1alpha3WorkloadPodGroupSchedulingPolicy(BaseConfiguredModel):
    """WorkloadPodGroupSchedulingPolicy defines the scheduling policy for a group of pods managed by a workload controller. Exactly one policy must be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadPodGroupSchedulingPolicy"
    )

    basic: Annotated[
        JsonType,
        Field(
            description="""basic specifies that standard, pod-by-pod Kubernetes scheduling behavior should be used.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    gang: Annotated[
        V1alpha3WorkloadPodGroupGangSchedulingPolicy,
        Field(
            description="""gang specifies all-or-nothing scheduling semantics.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3WorkloadPodGroupGangSchedulingPolicy)),
    ] = V1alpha3WorkloadPodGroupGangSchedulingPolicy()
