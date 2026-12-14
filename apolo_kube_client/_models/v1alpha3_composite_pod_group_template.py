from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none, _default_if_none
from .v1alpha3_composite_disruption_mode import V1alpha3CompositeDisruptionMode
from .v1alpha3_composite_pod_group_scheduling_constraints import (
    V1alpha3CompositePodGroupSchedulingConstraints,
)
from .v1alpha3_composite_pod_group_scheduling_policy import (
    V1alpha3CompositePodGroupSchedulingPolicy,
)
from .v1alpha3_pod_group_template import V1alpha3PodGroupTemplate


__all__ = ("V1alpha3CompositePodGroupTemplate",)


class V1alpha3CompositePodGroupTemplate(BaseConfiguredModel):
    """CompositePodGroupTemplate represents a template for a CompositePodGroup with a scheduling policy."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.CompositePodGroupTemplate"
    )

    composite_pod_group_templates: Annotated[
        list["V1alpha3CompositePodGroupTemplate | None"],
        Field(
            alias="compositePodGroupTemplates",
            description="""compositePodGroupTemplates is the list of templates for children CompositePodGroups. The maximum number of templates is 8. At least one entry in CompositePodGroupTemplates or PodGroupTemplates must be set.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    disruption_mode: Annotated[
        V1alpha3CompositeDisruptionMode,
        Field(
            alias="disruptionMode",
            description="""disruptionMode defines the mode in which a given CompositePodGroup can be disrupted. One of Single, All. This field is immutable.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3CompositeDisruptionMode)),
    ] = V1alpha3CompositeDisruptionMode()

    name: Annotated[
        str,
        Field(
            description="""name is a unique identifier for the CompositePodGroupTemplate within the Workload. It must be a DNS label. This field is required."""
        ),
    ]

    pod_group_templates: Annotated[
        list[V1alpha3PodGroupTemplate],
        Field(
            alias="podGroupTemplates",
            description="""podGroupTemplates is the list of templates for children PodGroups. The maximum number of templates is 8. At least one entry in CompositePodGroupTemplates or PodGroupTemplates must be set.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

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
            description="""priority is the value of priority of composite pod groups created from this template. Various system components use this field to find the priority of the composite pod group. When Priority Admission Controller is enabled, it prevents users from setting this field. The admission controller populates this field from PriorityClassName. The higher the value, the higher the priority. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    priority_class_name: Annotated[
        str | None,
        Field(
            alias="priorityClassName",
            description="""priorityClassName indicates the priority that should be considered when scheduling a composite pod group created from this template. If no priority class is specified, admission control can set this to the global default priority class if it exists. Otherwise, composite pod groups created from this template will have the priority set to zero. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    scheduling_constraints: Annotated[
        V1alpha3CompositePodGroupSchedulingConstraints,
        Field(
            alias="schedulingConstraints",
            description="""schedulingConstraints defines optional scheduling constraints (e.g. topology) for this CompositePodGroupTemplate. This field is immutable.""",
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
            description="""schedulingPolicy defines the scheduling policy for this template.""",
        ),
    ]
