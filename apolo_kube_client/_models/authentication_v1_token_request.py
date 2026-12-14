from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1_token_request_spec import V1TokenRequestSpec
from .v1_token_request_status import V1TokenRequestStatus


__all__ = ("AuthenticationV1TokenRequest",)


class AuthenticationV1TokenRequest(ResourceModel):
    """TokenRequest requests a token for a given service account."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.authentication.v1.TokenRequest"

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="authentication.k8s.io", kind="TokenRequest", version="v1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "authentication.k8s.io/v1"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "TokenRequest"

    metadata: Annotated[
        V1ObjectMeta,
        Field(
            description="""metadata is the standard object's metadata. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ObjectMeta)),
    ] = V1ObjectMeta()

    spec: Annotated[
        V1TokenRequestSpec,
        Field(
            description="""spec holds information about the request being evaluated""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1TokenRequestSpec)),
    ] = V1TokenRequestSpec()

    status: Annotated[
        V1TokenRequestStatus,
        Field(
            description="""status is filled in by the server and indicates whether the token can be authenticated.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1TokenRequestStatus)),
    ] = V1TokenRequestStatus()
