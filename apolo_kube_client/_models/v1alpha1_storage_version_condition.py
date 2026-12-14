from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha1StorageVersionCondition",)


class V1alpha1StorageVersionCondition(BaseConfiguredModel):
    """Describes the state of the storageVersion at a certain point."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.apiserverinternal.v1alpha1.StorageVersionCondition"
    )

    last_transition_time: Annotated[
        datetime | None,
        Field(
            alias="lastTransitionTime",
            description="""lastTransitionTime is the last time the condition transitioned from one status to another.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    message: Annotated[
        str,
        Field(
            description="""message is a human readable string indicating details about the transition."""
        ),
    ]

    observed_generation: Annotated[
        int | None,
        Field(
            alias="observedGeneration",
            description="""observedGeneration represents the .metadata.generation that the condition was set based upon, if field is set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    reason: Annotated[
        str, Field(description="""reason for the condition's last transition.""")
    ]

    status: Annotated[
        str,
        Field(description="""status of the condition, one of True, False, Unknown."""),
    ]

    type: Annotated[str, Field(description="""type of the condition.""")]
