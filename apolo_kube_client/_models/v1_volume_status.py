from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1_image_volume_status import V1ImageVolumeStatus


__all__ = ("V1VolumeStatus",)


class V1VolumeStatus(BaseConfiguredModel):
    """VolumeStatus represents the status of a mounted volume. At most one of its members must be specified."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.VolumeStatus"

    image: Annotated[
        V1ImageVolumeStatus | None,
        Field(
            description="""image represents an OCI object (a container image or artifact) pulled and mounted on the kubelet's host machine.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
