from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1alpha1_eviction_target import V1alpha1EvictionTarget


__all__ = ("V1alpha1EvictionSpec",)


class V1alpha1EvictionSpec(BaseConfiguredModel):
    """EvictionSpec is a specification of an Eviction."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.lifecycle.v1alpha1.EvictionSpec"

    target: Annotated[
        V1alpha1EvictionTarget,
        Field(
            description="""target contains a reference to an object (e.g. a pod) that should be evicted. This field is required and immutable."""
        ),
    ]
