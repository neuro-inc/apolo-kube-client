from typing import Annotated, ClassVar, Final

from pydantic import Field

from apolo_kube_client._typedefs import JsonType

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3WorkloadPodGroupDisruptionMode",)


class V1alpha3WorkloadPodGroupDisruptionMode(BaseConfiguredModel):
    """WorkloadPodGroupDisruptionMode defines how individual pods within a group can be disrupted. Exactly one mode must be set."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadPodGroupDisruptionMode"
    )

    all: Annotated[
        JsonType,
        Field(
            description="""all specifies that all pods in the group must be disrupted together.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}

    single: Annotated[
        JsonType,
        Field(
            description="""single specifies that pods can be disrupted independently from each other.""",
            exclude_if=lambda v: v == {},
        ),
    ] = {}
