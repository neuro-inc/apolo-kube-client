from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1ImageVolumeStatus",)


class V1ImageVolumeStatus(BaseConfiguredModel):
    """ImageVolumeStatus represents the image-based volume status."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.ImageVolumeStatus"

    image_ref: Annotated[
        str,
        Field(
            alias="imageRef",
            description="""ImageRef is the digest of the image used for this volume. It should have a value that's similar to the pod's status.containerStatuses[i].imageID. The ImageRef length should not exceed 256 characters.""",
        ),
    ]
