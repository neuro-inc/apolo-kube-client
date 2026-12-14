from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1TokenRequestStatus",)


class V1TokenRequestStatus(BaseConfiguredModel):
    """TokenRequestStatus is the result of a token request."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.authentication.v1.TokenRequestStatus"
    )

    expiration_timestamp: Annotated[
        datetime | None,
        Field(
            alias="expirationTimestamp",
            description="""expirationTimestamp is the time of expiration of the returned token.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    token: Annotated[
        str | None,
        Field(
            description="""token is the opaque bearer token.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
