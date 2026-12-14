from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import CollectionModel
from .utils import KubeMeta, _default_if_none
from .v1_list_meta import V1ListMeta
from .v1alpha3_resource_pool_status_request import V1alpha3ResourcePoolStatusRequest


__all__ = ("V1alpha3ResourcePoolStatusRequestList",)


class V1alpha3ResourcePoolStatusRequestList(
    CollectionModel[V1alpha3ResourcePoolStatusRequest]
):
    """ResourcePoolStatusRequestList is a collection of ResourcePoolStatusRequests."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.ResourcePoolStatusRequestList"
    )

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="resource.k8s.io",
        kind="ResourcePoolStatusRequestList",
        version="v1alpha3",
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "resource.k8s.io/v1alpha3"

    items: Annotated[
        list[V1alpha3ResourcePoolStatusRequest],
        Field(description="""Items is the list of ResourcePoolStatusRequests."""),
    ]

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "ResourcePoolStatusRequestList"

    metadata: Annotated[
        V1ListMeta,
        Field(
            description="""Standard list metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ListMeta)),
    ] = V1ListMeta()
