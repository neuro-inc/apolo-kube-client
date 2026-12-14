from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_volume_health_condition import V1VolumeHealthCondition


__all__ = ("V1VolumeHealthStatus",)


class V1VolumeHealthStatus(BaseConfiguredModel):
    """VolumeHealthStatus contains health information for a volume reported by the CSI controller plugin."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.VolumeHealthStatus"

    health_conditions: Annotated[
        list[V1VolumeHealthCondition],
        Field(
            alias="healthConditions",
            description="""conditions is the set of adverse conditions reported by the CSI controller plugin. An empty list means no adverse condition. At most 16 conditions may be reported.""",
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
