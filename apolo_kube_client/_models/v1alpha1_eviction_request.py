from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1alpha1_eviction_request_spec import V1alpha1EvictionRequestSpec
from .v1alpha1_eviction_request_status import V1alpha1EvictionRequestStatus


__all__ = ("V1alpha1EvictionRequest",)


class V1alpha1EvictionRequest(ResourceModel):
    """EvictionRequest defines a request that should ideally result in a graceful eviction of a .spec.target (e.g. termination of a pod).

    The evictionrequest-controller observes intents of all EvictionRequests and transforms them into Evictions.
      - .spec.requester is set as a label on the Eviction for easier lookup.
      - Each target can have a set of responders assigned to it. Eviction objects are observed by
        these responders, who implement the eviction logic and update the Eviction's status with
        progress.

    There is many-to-many relationship between EvictionRequests and Evictions in general. And many-to-one if the target is a  pod.

    If all requesters withdraw their eviction intent for a common target, the eviction will be canceled. Deleting an EvictionRequest also counts as a withdrawal. Once all EvictionRequest of a target are removed, the corresponding Evictions are eventually garbage collected."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionRequest"
    )

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="lifecycle.k8s.io", kind="EvictionRequest", version="v1alpha1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "lifecycle.k8s.io/v1alpha1"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "EvictionRequest"

    metadata: Annotated[
        V1ObjectMeta,
        Field(
            description="""metadata is the standard object metadata; More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ObjectMeta)),
    ] = V1ObjectMeta()

    spec: Annotated[
        V1alpha1EvictionRequestSpec,
        Field(
            description="""spec defines the eviction request specification. https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status"""
        ),
    ]

    status: Annotated[
        V1alpha1EvictionRequestStatus,
        Field(
            description="""status represents the most recently observed status of the eviction request. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha1EvictionRequestStatus)),
    ] = V1alpha1EvictionRequestStatus()
