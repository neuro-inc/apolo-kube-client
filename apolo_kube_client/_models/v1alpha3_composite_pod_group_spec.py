from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _default_if_none
from .v1alpha3_composite_disruption_mode import V1alpha3CompositeDisruptionMode
from .v1alpha3_composite_pod_group_scheduling_constraints import (
    V1alpha3CompositePodGroupSchedulingConstraints,
)
from .v1alpha3_composite_pod_group_scheduling_policy import (
    V1alpha3CompositePodGroupSchedulingPolicy,
)
from .v1alpha3_workload_reference import V1alpha3WorkloadReference


__all__ = ("V1alpha3CompositePodGroupSpec",)


class V1alpha3CompositePodGroupSpec(BaseConfiguredModel):
    """CompositePodGroupSpec defines the desired state of CompositePodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.CompositePodGroupSpec"
    )

    disruption_mode: Annotated[
        V1alpha3CompositeDisruptionMode,
        Field(
            alias="disruptionMode",
            description="""disruptionMode defines the mode in which a given CompositePodGroup can be disrupted. Controllers are expected to fill this field by copying it from a CompositePodGroupTemplate. One of Single, All. Defaults to Single if unset. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3CompositeDisruptionMode)),
    ] = V1alpha3CompositeDisruptionMode()

    parent_composite_pod_group_name: Annotated[
        str | None,
        Field(
            alias="parentCompositePodGroupName",
            description="""parentCompositePodGroupName contains the name of the parent composite pod group within the same namespace as this composite pod group. It must be a DNS name. If it's nil, then this composite pod group is a root of a workload's hierarchy. This field is immutable.""",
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
            description="""priority is the value of priority of this composite pod group. Various system components use this field to find the priority of the composite pod group. When Priority Admission Controller is enabled, it prevents users from setting this field. The admission controller populates this field from PriorityClassName. The higher the value, the higher the priority. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority_class_name: Annotated[
        str | None,
        Field(
            alias="priorityClassName",
            description="""priorityClassName defines the priority that should be considered when scheduling this CompositePodGroup. Controllers are expected to fill this field by copying it from a CompositePodGroupTemplate. If left unspecified, it is validated and resolved similarly to the PriorityClassName field in Pods (i.e. if no priority class is specified, admission control can set this to the global default priority class if it exists. Otherwise, the composite pod group's priority will be zero). This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    scheduling_constraints: Annotated[
        V1alpha3CompositePodGroupSchedulingConstraints,
        Field(
            alias="schedulingConstraints",
            description="""schedulingConstraints defines optional scheduling constraints (e.g. topology) for this CompositePodGroup. Controllers are expected to fill this field by copying it from a CompositePodGroupTemplate. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(
            _default_if_none(V1alpha3CompositePodGroupSchedulingConstraints)
        ),
    ] = V1alpha3CompositePodGroupSchedulingConstraints()

    scheduling_policy: Annotated[
        V1alpha3CompositePodGroupSchedulingPolicy,
        Field(
            alias="schedulingPolicy",
            description="""schedulingPolicy defines the scheduling policy for this instance of the CompositePodGroup. Controllers are expected to fill this field by copying it from a CompositePodGroupTemplate. This field is immutable.""",
        ),
    ]

    workload_ref: Annotated[
        V1alpha3WorkloadReference,
        Field(
            alias="workloadRef",
            description="""workloadRef references an optional CompositePodGroup template within the Workload object that was used to create the CompositePodGroup. This field is required. This field is immutable.""",
        ),
    ]
