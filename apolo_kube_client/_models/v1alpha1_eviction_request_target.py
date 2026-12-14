from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1alpha1_eviction_request_pod_reference import V1alpha1EvictionRequestPodReference


__all__ = ("V1alpha1EvictionRequestTarget",)


class V1alpha1EvictionRequestTarget(BaseConfiguredModel):
    """EvictionRequestTarget contains a reference to an object that should be evicted."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionRequestTarget"
    )

    pod: Annotated[
        V1alpha1EvictionRequestPodReference | None,
        Field(
            description="""pod references a pod that is subject to eviction/termination. Pods that are part of a PodGroup (.spec.schedulingGroup is set) are not supported.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
