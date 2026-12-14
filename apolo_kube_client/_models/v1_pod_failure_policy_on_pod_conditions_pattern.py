from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1PodFailurePolicyOnPodConditionsPattern",)


class V1PodFailurePolicyOnPodConditionsPattern(BaseConfiguredModel):
    """PodFailurePolicyOnPodConditionsPattern describes a pattern for matching an actual pod condition type."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.batch.v1.PodFailurePolicyOnPodConditionsPattern"
    )

    status: Annotated[
        str | None,
        Field(
            description="""Specifies the required Pod condition status. To match a pod condition it is required that the specified status equals the pod condition status. Defaults to True.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    type: Annotated[
        str,
        Field(
            description="""Specifies the required Pod condition type. To match a pod condition it is required that specified type equals the pod condition type."""
        ),
    ]
