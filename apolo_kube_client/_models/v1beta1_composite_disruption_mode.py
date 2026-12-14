from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel


__all__ = ("V1beta1CompositeDisruptionMode",)


class V1beta1CompositeDisruptionMode(BaseConfiguredModel):
    """CompositeDisruptionMode defines how individual entities within a composite pod group can be disrupted. Exactly one mode must be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1beta1.CompositeDisruptionMode"
    )

    all: Annotated[
        JsonType,
        Field(
            description="""all specifies that all children groups can only be disrupted together.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    single: Annotated[
        JsonType,
        Field(
            description="""single specifies that children groups can be disrupted independently from each other.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}
