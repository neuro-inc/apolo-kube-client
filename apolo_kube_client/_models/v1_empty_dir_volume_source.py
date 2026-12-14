from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1EmptyDirVolumeSource",)


class V1EmptyDirVolumeSource(BaseConfiguredModel):
    """Represents an empty directory for a pod. Empty directory volumes support ownership management and SELinux relabeling."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.EmptyDirVolumeSource"

    medium: Annotated[
        str | None,
        Field(
            description="""medium represents what type of storage medium should back this directory. The default is "" which means to use the node's default medium. Must be an empty string (default) or Memory. More info: https://kubernetes.io/docs/concepts/storage/volumes#emptydir""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    mode: Annotated[
        int | None,
        Field(
            description="""mode specifies the permission bits for the emptyDir directory, in numeric notation (e.g., 0755, 01777). Must be a value between 0000 and 01777. If not specified, defaults to 0777. This might be in conflict with other options that affect the file mode, like fsGroup. If fsGroup is specified, the fsGroup permissions will override the mode specified here. This field has no effect on Windows. This field is alpha and requires EmptyDirVolumeMode featuregate to be enabled.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    size_limit: Annotated[
        str | None,
        Field(
            alias="sizeLimit",
            description="""sizeLimit is the total amount of local storage required for this EmptyDir volume. The size limit is also applicable for memory medium. The maximum usage on memory medium EmptyDir would be the minimum value between the SizeLimit specified here and the sum of memory limits of all containers in a pod. The default is nil which means that the limit is undefined. More info: https://kubernetes.io/docs/concepts/storage/volumes#emptydir""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
