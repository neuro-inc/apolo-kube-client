from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1alpha3_pod_group_spec import V1alpha3PodGroupSpec
from .v1alpha3_pod_group_status import V1alpha3PodGroupStatus


__all__ = ("V1alpha3PodGroup",)


class V1alpha3PodGroup(ResourceModel):
    """PodGroup represents a runtime instance of pods grouped together. PodGroups are created by workload controllers (Job, LWS, JobSet, etc...) from Workload.podGroupTemplates. PodGroup API enablement is toggled by the GenericWorkload feature gate."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.scheduling.v1alpha3.PodGroup"

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="scheduling.k8s.io", kind="PodGroup", version="v1alpha3"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "scheduling.k8s.io/v1alpha3"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "PodGroup"

    metadata: Annotated[
        V1ObjectMeta,
        Field(
            description="""metadata is the standard object metadata. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ObjectMeta)),
    ] = V1ObjectMeta()

    spec: Annotated[
        V1alpha3PodGroupSpec,
        Field(description="""spec defines the desired state of the PodGroup."""),
    ]

    status: Annotated[
        V1alpha3PodGroupStatus,
        Field(
            description="""status represents the current observed state of the PodGroup.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha3PodGroupStatus)),
    ] = V1alpha3PodGroupStatus()
