from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1beta1_pod_group_spec import V1beta1PodGroupSpec
from .v1beta1_pod_group_status import V1beta1PodGroupStatus


__all__ = ("V1beta1PodGroup",)


class V1beta1PodGroup(ResourceModel):
    """PodGroup represents a runtime instance of pods grouped together. PodGroups are created by workload controllers (Job, LWS, JobSet, etc...) from Workload.podGroupTemplates. PodGroup API enablement is toggled by the GenericWorkload feature gate."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.scheduling.v1beta1.PodGroup"

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="scheduling.k8s.io", kind="PodGroup", version="v1beta1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "scheduling.k8s.io/v1beta1"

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
        V1beta1PodGroupSpec,
        Field(description="""spec defines the desired state of the PodGroup."""),
    ]

    status: Annotated[
        V1beta1PodGroupStatus,
        Field(
            description="""status represents the current observed state of the PodGroup.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1beta1PodGroupStatus)),
    ] = V1beta1PodGroupStatus()
