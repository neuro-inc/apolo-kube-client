from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1GroupResource",)


class V1GroupResource(BaseConfiguredModel):
    """GroupResource specifies a Group and a Resource, but does not force a version.  This is useful for identifying concepts during lookup stages without having partially valid types"""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.apimachinery.pkg.apis.meta.v1.GroupResource"
    )

    group: Annotated[str, Field()]

    resource: Annotated[str, Field()]
