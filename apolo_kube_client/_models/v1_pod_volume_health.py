from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_volume_health_condition import V1VolumeHealthCondition


__all__ = ("V1PodVolumeHealth",)


class V1PodVolumeHealth(BaseConfiguredModel):
    """PodVolumeHealth contains health information for a volume used by a pod, reported by the CSI node plugin via the kubelet."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.PodVolumeHealth"

    health_conditions: Annotated[
        list[V1VolumeHealthCondition],
        Field(
            alias="healthConditions",
            description="""conditions is the set of adverse conditions reported by the CSI node plugin for this volume on this node. At most 16 conditions may be reported.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    last_transition_time: Annotated[
        datetime | None,
        Field(
            alias="lastTransitionTime",
            description="""lastTransitionTime is when the current set of conditions first appeared.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    name: Annotated[
        str, Field(description="""name matches an entry in pod.spec.volumes.""")
    ]
