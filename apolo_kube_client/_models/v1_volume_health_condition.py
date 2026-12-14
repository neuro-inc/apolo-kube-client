from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1VolumeHealthCondition",)


class V1VolumeHealthCondition(BaseConfiguredModel):
    """VolumeHealthCondition represents an adverse health condition reported for a volume."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.VolumeHealthCondition"

    message: Annotated[
        str | None,
        Field(
            description="""message is a human-readable description. Maximum permitted length of a message is 1024 bytes.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    reason: Annotated[
        str,
        Field(
            description="""reason is a brief CamelCase machine-parseable reason. Together with status it forms the unique identity of a condition entry. Maximum permitted length of a reason is 256 bytes."""
        ),
    ]

    status: Annotated[
        str,
        Field(
            description="""status is the machine-parseable health category. Possible values: - "Inaccessible": the volume cannot be accessed. - "DataLoss": data loss has been detected on the volume. - "Degraded": the volume is functioning with reduced capability."""
        ),
    ]
