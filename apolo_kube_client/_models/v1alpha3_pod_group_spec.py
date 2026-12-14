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
from .v1alpha3_workload_reference import V1alpha3WorkloadReference


__all__ = ("V1alpha3PodGroupSpec",)


class V1alpha3PodGroupSpec(BaseConfiguredModel):
    """PodGroupSpec defines the desired state of a PodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.scheduling.v1alpha3.PodGroupSpec"

    disruption_mode: Annotated[
        V1alpha3DisruptionMode,
        Field(
            alias="disruptionMode",
            description="""disruptionMode defines the mode in which a given PodGroup can be disrupted. Controllers are expected to fill this field by copying it from a PodGroupTemplate. One of Single, All. Defaults to Single if unset. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3DisruptionMode)),
    ] = V1alpha3DisruptionMode()

    parent_composite_pod_group_name: Annotated[
        str | None,
        Field(
            alias="parentCompositePodGroupName",
            description="""parentCompositePodGroupName contains the name of the parent composite pod group within the same namespace as this pod group. If it's nil, then this pod group is a root of a workload's hierarchy. This field is used only when the CompositePodGroup feature gate is enabled. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    preemption_policy: Annotated[
        str | None,
        Field(
            alias="preemptionPolicy",
            description="""preemptionPolicy is the Policy for preempting pods/podgroups with lower priority. One of Never, PreemptLowerPriority. Defaults to PreemptLowerPriority if unset. When Priority Admission Controller is enabled, it populates this field from PriorityClassName, and defaults to PreemptLowerPriority if value is unset in PriorityClass. This field is immutable. This field is available only when the PodGroupPreemptionPolicy feature gate is enabled.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority: Annotated[
        int | None,
        Field(
            description="""priority is the value of priority of this pod group. Various system components use this field to find the priority of the pod group. When Priority Admission Controller is enabled, it prevents users from setting this field. The admission controller populates this field from PriorityClassName. The higher the value, the higher the priority. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority_class_name: Annotated[
        str | None,
        Field(
            alias="priorityClassName",
            description="""priorityClassName defines the priority that should be considered when scheduling this pod group. Controllers are expected to fill this field by copying it from a PodGroupTemplate. Otherwise, it is validated and resolved similarly to the PriorityClassName on PodGroupTemplate (i.e. if no priority class is specified, admission control can set this to the global default priority class if it exists. Otherwise, the pod group's priority will be zero). This field is immutable.""",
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
            description="""schedulingConstraints defines optional scheduling constraints (e.g. topology) for this PodGroup. Controllers are expected to fill this field by copying it from a PodGroupTemplate. This field is immutable. This field is only available when the TopologyAwareWorkloadScheduling feature gate is enabled.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3PodGroupSchedulingConstraints)),
    ] = V1alpha3PodGroupSchedulingConstraints()

    scheduling_policy: Annotated[
        V1alpha3PodGroupSchedulingPolicy,
        Field(
            alias="schedulingPolicy",
            description="""schedulingPolicy defines the scheduling policy for this instance of the PodGroup. Controllers are expected to fill this field by copying it from a PodGroupTemplate.""",
        ),
    ]

    workload_ref: Annotated[
        V1alpha3WorkloadReference | None,
        Field(
            alias="workloadRef",
            description="""workloadRef references an optional PodGroup template within the Workload object that was used to create the PodGroup. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
