from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none, _default_if_none
from .v1_bound_object_reference import V1BoundObjectReference


__all__ = ("V1TokenRequestSpec",)


class V1TokenRequestSpec(BaseConfiguredModel):
    """TokenRequestSpec contains client provided parameters of a token request."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.authentication.v1.TokenRequestSpec"
    )

    attestations: Annotated[
        dict[str, list[str]],
        Field(
            description="""attestations is a map of well-known keys to string-slice values. The values for each key have a specific semantic meaning, which is documented on the key definition. Requesters of tokens may ask the Kubernetes API Server to attest to certain claims. The API Server may perform authorization checks depending on the key of this map.""",
            exclude_if=lambda v: v == {},
        ),
        BeforeValidator(_collection_if_none("{}")),
    ] = {}

    audiences: Annotated[
        list[str],
        Field(
            description="""audiences are the intendend audiences of the token. A recipient of a token must identify themself with an identifier in the list of audiences of the token, and otherwise should reject the token. A token issued for multiple audiences may be used to authenticate against any of the audiences listed but implies a high degree of trust between the target audiences.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    bound_object_ref: Annotated[
        V1BoundObjectReference,
        Field(
            alias="boundObjectRef",
            description="""boundObjectRef is a reference to an object that the token will be bound to. The token will only be valid for as long as the bound object exists. NOTE: The API server's TokenReview endpoint will validate the BoundObjectRef, but other audiences may not. Keep ExpirationSeconds small if you want prompt revocation.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1BoundObjectReference)),
    ] = V1BoundObjectReference()

    expiration_seconds: Annotated[
        int | None,
        Field(
            alias="expirationSeconds",
            description="""expirationSeconds is the requested duration of validity of the request. The token issuer may return a token with a different validity duration so a client needs to check the 'expiration' field in a response.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
