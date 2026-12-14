from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none, _default_if_none
from .v1alpha3_disruption_mode import V1alpha3DisruptionMode
from .v1alpha3_pod_group_resource_claim import V1alpha3PodGroupResourceClaim
from .v1alpha3_pod_group_scheduling_constraints import (
    V1alpha3PodGroupSchedulingConstraints,
)
from .v1alpha3_pod_group_scheduling_policy import V1alpha3PodGroupSchedulingPolicy


__all__ = ("V1alpha3PodGroupTemplate",)


class V1alpha3PodGroupTemplate(BaseConfiguredModel):
    """PodGroupTemplate represents a template for a set of pods with a scheduling policy."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.PodGroupTemplate"
    )

    disruption_mode: Annotated[
        V1alpha3DisruptionMode,
        Field(
            alias="disruptionMode",
            description="""disruptionMode defines the mode in which a given PodGroup can be disrupted. One of Single, All. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3DisruptionMode)),
    ] = V1alpha3DisruptionMode()

    name: Annotated[
        str,
        Field(
            description="""name is a unique identifier for the PodGroupTemplate within the Workload. It must be a DNS label. This field is immutable."""
        ),
    ]

    preemption_policy: Annotated[
        str | None,
        Field(
            alias="preemptionPolicy",
            description="""preemptionPolicy is the Policy for preempting pods/podgroups with lower priority. One of Never, PreemptLowerPriority. This field is immutable. This field is available only when the PodGroupPreemptionPolicy feature gate is enabled.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority: Annotated[
        int | None,
        Field(
            description="""priority is the value of priority of pod groups created from this template. Various system components use this field to find the priority of the pod group. The higher the value, the higher the priority. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority_class_name: Annotated[
        str | None,
        Field(
            alias="priorityClassName",
            description="""priorityClassName indicates the priority that should be considered when scheduling a pod group created from this template. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    resource_claims: Annotated[
        list[V1alpha3PodGroupResourceClaim],
        Field(
            alias="resourceClaims",
            description="""resourceClaims defines which ResourceClaims may be shared among Pods in the group. Pods consume the devices allocated to a PodGroup's claim by defining a claim in its own Spec.ResourceClaims that matches the PodGroup's claim exactly. The claim must have the same name and refer to the same ResourceClaim or ResourceClaimTemplate.

This is a beta-level field and requires that the DRAWorkloadResourceClaims feature gate is enabled.

This field is immutable.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    scheduling_constraints: Annotated[
        V1alpha3PodGroupSchedulingConstraints,
        Field(
            alias="schedulingConstraints",
            description="""schedulingConstraints defines optional scheduling constraints (e.g. topology) for this PodGroupTemplate. This field is only available when the TopologyAwareWorkloadScheduling feature gate is enabled. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3PodGroupSchedulingConstraints)),
    ] = V1alpha3PodGroupSchedulingConstraints()

    scheduling_policy: Annotated[
        V1alpha3PodGroupSchedulingPolicy,
        Field(
            alias="schedulingPolicy",
            description="""schedulingPolicy defines the scheduling policy for this PodGroupTemplate.""",
        ),
    ]
