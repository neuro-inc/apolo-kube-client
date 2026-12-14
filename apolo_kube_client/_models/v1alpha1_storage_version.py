from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from apolo_kube_client._typedefs import JsonType

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1alpha1_storage_version_status import V1alpha1StorageVersionStatus


__all__ = ("V1alpha1StorageVersion",)


class V1alpha1StorageVersion(ResourceModel):
    """Storage version of a specific resource."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.apiserverinternal.v1alpha1.StorageVersion"
    )

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="internal.apiserver.k8s.io", kind="StorageVersion", version="v1alpha1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "internal.apiserver.k8s.io/v1alpha1"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "StorageVersion"

    metadata: Annotated[
        V1ObjectMeta,
        Field(
            description="""metadata is the standard object metadata. The name is <group>.<resource>."""
        ),
    ]

    spec: Annotated[
        JsonType,
        Field(
            description="""spec is an empty spec. It is here to comply with Kubernetes API style.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    status: Annotated[
        V1alpha1StorageVersionStatus,
        Field(
            description="""status on the version the API server instance can decode from and encode objects to when persisting objects in the backend.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1alpha1StorageVersionStatus)),
    ] = V1alpha1StorageVersionStatus()
