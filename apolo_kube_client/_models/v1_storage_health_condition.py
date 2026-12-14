from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1StorageHealthCondition",)


class V1StorageHealthCondition(BaseConfiguredModel):
    """StorageHealthCondition represents an adverse health condition reported by a CSI driver for its storage backend on a node."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.storage.v1.StorageHealthCondition"
    )

    access_mode: Annotated[
        str | None,
        Field(
            alias="accessMode",
            description="""accessMode is the access mode affected. Nil means all access modes are affected.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    last_transition_time: Annotated[
        datetime | None,
        Field(
            alias="lastTransitionTime",
            description="""lastTransitionTime is when this condition first appeared at its current state.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    message: Annotated[
        str | None,
        Field(
            description="""message is a human-readable description. Maximum permitted length of a message is 1024 characters.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    reason: Annotated[
        str,
        Field(
            description="""reason is a brief CamelCase machine-parseable reason. Maximum permitted length of a reason is 256 characters."""
        ),
    ]

    status: Annotated[
        str,
        Field(
            description="""status is the health status category. One of "StorageUnreachable", "StorageDegraded"."""
        ),
    ]

    volume_mode: Annotated[
        str | None,
        Field(
            alias="volumeMode",
            description="""volumeMode is the volume mode affected. Nil means both are affected.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
