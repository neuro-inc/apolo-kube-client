from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import CollectionModel
from .utils import KubeMeta, _default_if_none
from .v1_list_meta import V1ListMeta
from .v1beta1_storage_version_migration import V1beta1StorageVersionMigration


__all__ = ("V1beta1StorageVersionMigrationList",)


class V1beta1StorageVersionMigrationList(
    CollectionModel[V1beta1StorageVersionMigration]
):
    """StorageVersionMigrationList is a collection of storage version migrations."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.storagemigration.v1beta1.StorageVersionMigrationList"
    )

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="storagemigration.k8s.io",
        kind="StorageVersionMigrationList",
        version="v1beta1",
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "storagemigration.k8s.io/v1beta1"

    items: Annotated[
        list[V1beta1StorageVersionMigration],
        Field(description="""Items is the list of StorageVersionMigration"""),
    ]

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "StorageVersionMigrationList"

    metadata: Annotated[
        V1ListMeta,
        Field(
            description="""Standard list metadata More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ListMeta)),
    ] = V1ListMeta()
