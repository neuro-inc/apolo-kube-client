from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none


__all__ = ("V1alpha1ServerStorageVersion",)


class V1alpha1ServerStorageVersion(BaseConfiguredModel):
    """An API server instance reports the version it can decode and the version it encodes objects to when persisting objects in the backend."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.apiserverinternal.v1alpha1.ServerStorageVersion"
    )

    api_server_id: Annotated[
        str,
        Field(
            alias="apiServerID",
            description="""apiServerID is the ID of the reporting API server.""",
        ),
    ]

    decodable_versions: Annotated[
        list[str],
        Field(
            alias="decodableVersions",
            description="""decodableVersions are the encoding versions the API server can handle to decode. The API server can decode objects encoded in these versions. The encodingVersion must be included in the decodableVersions.""",
        ),
    ]

    encoding_version: Annotated[
        str,
        Field(
            alias="encodingVersion",
            description="""encodingVersion the API server encodes the object to when persisting it in the backend (e.g., etcd).""",
        ),
    ]

    served_versions: Annotated[
        list[str],
        Field(
            alias="servedVersions",
            description="""servedVersions lists all versions the API server can serve. DecodableVersions must include all ServedVersions.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
