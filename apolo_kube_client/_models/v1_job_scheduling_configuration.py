from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none, _default_if_none
from .v1alpha3_workload_pod_group_disruption_mode import (
    V1alpha3WorkloadPodGroupDisruptionMode,
)
from .v1alpha3_workload_pod_group_resource_claim import (
    V1alpha3WorkloadPodGroupResourceClaim,
)
from .v1alpha3_workload_pod_group_scheduling_constraints import (
    V1alpha3WorkloadPodGroupSchedulingConstraints,
)
from .v1alpha3_workload_pod_group_scheduling_policy import (
    V1alpha3WorkloadPodGroupSchedulingPolicy,
)


__all__ = ("V1JobSchedulingConfiguration",)


class V1JobSchedulingConfiguration(BaseConfiguredModel):
    """JobSchedulingConfiguration composes the reusable workload-aware scheduling building blocks."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.batch.v1.JobSchedulingConfiguration"
    )

    disruption_mode: Annotated[
        V1alpha3WorkloadPodGroupDisruptionMode,
        Field(
            alias="disruptionMode",
            description="""DisruptionMode defines the mode in which the Job's pods can be disrupted. One of Single, All. This field is immutable after creation: it may not be added or removed, and the selected mode may not be changed.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3WorkloadPodGroupDisruptionMode)),
    ] = V1alpha3WorkloadPodGroupDisruptionMode()

    resource_claims: Annotated[
        list[V1alpha3WorkloadPodGroupResourceClaim],
        Field(
            alias="resourceClaims",
            description="""ResourceClaims defines which ResourceClaims may be shared among Pods in the Job. Pods consume the devices allocated to a PodGroup's claim by defining a claim in its own Spec.ResourceClaims that matches the PodGroup's claim exactly. The claim must have the same name and refer to the same ResourceClaim or ResourceClaimTemplate. At most 4 claims may be set, matching the limit on the resulting PodGroup. This list is immutable after creation: entries may neither be added, removed, nor modified.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    scheduling_constraints: Annotated[
        V1alpha3WorkloadPodGroupSchedulingConstraints,
        Field(
            alias="schedulingConstraints",
            description="""SchedulingConstraints defines scheduling constraints (e.g. topology) for the Job's pods. This field is immutable after creation.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(
            _default_if_none(V1alpha3WorkloadPodGroupSchedulingConstraints)
        ),
    ] = V1alpha3WorkloadPodGroupSchedulingConstraints()

    scheduling_policy: Annotated[
        V1alpha3WorkloadPodGroupSchedulingPolicy,
        Field(
            alias="schedulingPolicy",
            description="""SchedulingPolicy defines the scheduling policy for this Job. Exactly one of Basic or Gang must be set. This field is immutable after creation: the policy may not be added or removed. The policy variant (basic/gang) is frozen by hand-written validation; only schedulingPolicy.gang.minCount may be changed.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3WorkloadPodGroupSchedulingPolicy)),
    ] = V1alpha3WorkloadPodGroupSchedulingPolicy()
