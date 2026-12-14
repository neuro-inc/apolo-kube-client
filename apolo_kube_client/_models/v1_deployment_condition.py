from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1DeploymentCondition",)


class V1DeploymentCondition(BaseConfiguredModel):
    """DeploymentCondition describes the state of a deployment at a certain point."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.apps.v1.DeploymentCondition"

    last_transition_time: Annotated[
        datetime | None,
        Field(
            alias="lastTransitionTime",
            description="""Last time the condition transitioned from one status to another.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    last_update_time: Annotated[
        datetime | None,
        Field(
            alias="lastUpdateTime",
            description="""The last time this condition was updated.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    message: Annotated[
        str | None,
        Field(
            description="""A human readable message indicating details about the transition.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    reason: Annotated[
        str | None,
        Field(
            description="""The reason for the condition's last transition.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    status: Annotated[
        str | None,
        Field(
            description="""Status of the condition, one of True, False, Unknown.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    type: Annotated[
        str | None,
        Field(
            description="""Type of deployment condition.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
