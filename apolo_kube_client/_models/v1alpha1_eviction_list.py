from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import CollectionModel
from .utils import KubeMeta, _default_if_none
from .v1_list_meta import V1ListMeta
from .v1alpha1_eviction import V1alpha1Eviction


__all__ = ("V1alpha1EvictionList",)


class V1alpha1EvictionList(CollectionModel[V1alpha1Eviction]):
    """EvictionList contains a list of Eviction resources."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.lifecycle.v1alpha1.EvictionList"

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="lifecycle.k8s.io", kind="EvictionList", version="v1alpha1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "lifecycle.k8s.io/v1alpha1"

    items: Annotated[
        list[V1alpha1Eviction], Field(description="""items is the list of Evictions.""")
    ]

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "EvictionList"

    metadata: Annotated[
        V1ListMeta,
        Field(
            description="""metadata is the standard list metadata. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ListMeta)),
    ] = V1ListMeta()
