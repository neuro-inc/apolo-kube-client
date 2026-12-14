from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3TypedLocalObjectReference",)


class V1alpha3TypedLocalObjectReference(BaseConfiguredModel):
    """TypedLocalObjectReference allows to reference typed object inside the same namespace."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.TypedLocalObjectReference"
    )

    api_group: Annotated[
        str | None,
        Field(
            alias="apiGroup",
            description="""apiGroup is the group for the resource being referenced. If APIGroup is empty, the specified Kind must be in the core API group. For any other third-party types, setting APIGroup is required. It must be a DNS subdomain.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    kind: Annotated[
        str,
        Field(
            description="""kind is the type of resource being referenced. It must be a path segment name."""
        ),
    ]

    name: Annotated[
        str,
        Field(
            description="""name is the name of resource being referenced. It must be a path segment name."""
        ),
    ]
