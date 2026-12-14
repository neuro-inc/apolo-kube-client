from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base import ResourceModel
from .utils import KubeMeta, _default_if_none
from .v1_object_meta import V1ObjectMeta
from .v1_pod_disruption_budget_spec import V1PodDisruptionBudgetSpec
from .v1_pod_disruption_budget_status import V1PodDisruptionBudgetStatus


__all__ = ("V1PodDisruptionBudget",)


class V1PodDisruptionBudget(ResourceModel):
    """PodDisruptionBudget is an object to define the max disruption that can be caused to a collection of pods"""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.policy.v1.PodDisruptionBudget"

    kubernetes_meta: ClassVar[Final[tuple[KubeMeta, ...]]] = KubeMeta(
        group="policy", kind="PodDisruptionBudget", version="v1"
    )

    api_version: Annotated[
        str,
        Field(
            alias="apiVersion",
            description="""APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#resources""",
        ),
    ] = "policy/v1"

    kind: Annotated[
        str,
        Field(
            description="""Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#types-kinds"""
        ),
    ] = "PodDisruptionBudget"

    metadata: Annotated[
        V1ObjectMeta,
        Field(
            description="""metadata is the standard object's metadata. More info: https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#metadata""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1ObjectMeta)),
    ] = V1ObjectMeta()

    spec: Annotated[
        V1PodDisruptionBudgetSpec,
        Field(
            description="""spec is the specification of the desired behavior of the PodDisruptionBudget.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1PodDisruptionBudgetSpec)),
    ] = V1PodDisruptionBudgetSpec()

    status: Annotated[
        V1PodDisruptionBudgetStatus,
        Field(
            description="""status is the most recently observed status of the PodDisruptionBudget.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1PodDisruptionBudgetStatus)),
    ] = V1PodDisruptionBudgetStatus()
