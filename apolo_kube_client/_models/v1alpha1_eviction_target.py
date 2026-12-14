from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1alpha1_eviction_pod_reference import V1alpha1EvictionPodReference


__all__ = ("V1alpha1EvictionTarget",)


class V1alpha1EvictionTarget(BaseConfiguredModel):
    """EvictionTarget contains a reference to an object that should be evicted."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionTarget"
    )

    pod: Annotated[
        V1alpha1EvictionPodReference | None,
        Field(
            description="""pod references a pod that is subject to eviction/termination. Pods that are part of a PodGroup (.spec.schedulingGroup is set) are not supported.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
