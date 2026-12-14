from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3DisruptionMode",)


class V1alpha3DisruptionMode(BaseConfiguredModel):
    """DisruptionMode defines how individual entities within a group can be disrupted. Exactly one mode can be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.DisruptionMode"
    )

    all: Annotated[
        JsonType,
        Field(
            description="""all specifies that all children can only be disrupted together.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    single: Annotated[
        JsonType,
        Field(
            description="""single specifies that children can be disrupted independently from each other.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}
