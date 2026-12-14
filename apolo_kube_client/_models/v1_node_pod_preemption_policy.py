from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none


__all__ = ("V1NodePodPreemptionPolicy",)


class V1NodePodPreemptionPolicy(BaseConfiguredModel):
    """NodePodPreemptionPolicy defines the node-level policies governing preemption for pods on this node."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.NodePodPreemptionPolicy"

    disable_resize_preemption: Annotated[
        list[str],
        Field(
            alias="disableResizePreemption",
            description="""DisableResizePreemption lists the owners (e.g., autoscalers, operators, administrators) that have requested to disable scheduler and Kubelet preemption for in-place pod resize on this node. If this list is non-empty, resize-induced preemption is disabled on this node. This is an alpha field and requires enabling the InPlacePodVerticalScalingSchedulerPreemption feature gate.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
