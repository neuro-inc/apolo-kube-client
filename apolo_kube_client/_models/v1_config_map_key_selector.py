from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1ConfigMapKeySelector",)


class V1ConfigMapKeySelector(BaseConfiguredModel):
    """Selects a key from a ConfigMap."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.ConfigMapKeySelector"

    key: Annotated[
        str,
        Field(
            description="""The key to select from the ConfigMap's Data field. Keys in the BinaryData field are not currently propagated to container env vars."""
        ),
    ]

    name: Annotated[
        str | None,
        Field(
            description="""Name of the referent. This field is effectively required, but due to backwards compatibility is allowed to be empty. Instances of this type with an empty value here are almost certainly wrong. More info: https://kubernetes.io/docs/concepts/overview/working-with-objects/names/#names""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    optional: Annotated[
        bool | None,
        Field(
            description="""Specify whether the ConfigMap or its key must be defined""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
