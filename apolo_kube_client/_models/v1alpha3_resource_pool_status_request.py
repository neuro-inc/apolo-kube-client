from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base import ResourceModel
from .utils import KubeMeta
from .v1_object_meta import V1ObjectMeta
from .v1alpha3_resource_pool_status_request_spec import (
    V1alpha3ResourcePoolStatusRequestSpec,
)
from .v1alpha3_resource_pool_status_request_status import (
    V1alpha3ResourcePoolStatusRequestStatus,
)


__all__ = ("V1alpha3ResourcePoolStatusRequest",)


class V1alpha3ResourcePoolStatusRequest(ResourceModel):
    """ResourcePoolStatusRequest triggers a one-time calculation of resource pool status based on the provided filters. Once status is set, the request is considered complete and will not be reprocessed. Users should delete and recreate requests to get updated information."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.ResourcePoolStatusRequest"
    )

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="resource.k8s.io", kind="ResourcePoolStatusRequest", version="v1alpha3"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "resource.k8s.io/v1alpha3"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "ResourcePoolStatusRequest"

    metadata: Annotated[V1ObjectMeta, Field(description="""Standard object metadata""")]

    spec: Annotated[
        V1alpha3ResourcePoolStatusRequestSpec,
        Field(
            description="""Spec defines the filters for which pools to include in the status. The spec is immutable once created."""
        ),
    ]

    status: Annotated[
        V1alpha3ResourcePoolStatusRequestStatus | None,
        Field(
            description="""Status is populated by the controller with the calculated pool status. When status is non-nil, the request is considered complete and the entire object becomes immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
