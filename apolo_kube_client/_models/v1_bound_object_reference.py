from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1BoundObjectReference",)


class V1BoundObjectReference(BaseConfiguredModel):
    """BoundObjectReference is a reference to an object that a token is bound to."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.authentication.v1.BoundObjectReference"
    )

    api_version: Annotated[
        str | None,
        Field(
            alias="apiVersion",
            description="""apiVersion is API version of the referent.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    kind: Annotated[
        str | None,
        Field(
            description="""kind of the referent. Valid kinds are 'Pod', 'Secret', 'Node', 'ValidatingWebhookConfiguration', and 'MutatingWebhookConfiguration'.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    name: Annotated[
        str | None,
        Field(description="""name of the referent.""", exclude_if=lambda v: v is None),
    ] = None

    uid: Annotated[
        str | None,
        Field(description="""uid of the referent.""", exclude_if=lambda v: v is None),
    ] = None
