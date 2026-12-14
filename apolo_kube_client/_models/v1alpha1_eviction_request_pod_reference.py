from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha1EvictionRequestPodReference",)


class V1alpha1EvictionRequestPodReference(BaseConfiguredModel):
    """EvictionRequestPodReference contains enough information to locate the referenced pod inside the same namespace."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionRequestPodReference"
    )

    name: Annotated[
        str, Field(description="""name of the target. This field is required.""")
    ]

    uid: Annotated[
        str,
        Field(
            description="""uid of the target. It can be found in .metadata.uid of the target and is a lowercase UUID in 8-4-4-4-12 format. This field is required."""
        ),
    ]
