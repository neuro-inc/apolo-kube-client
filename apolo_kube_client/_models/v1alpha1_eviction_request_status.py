from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_condition import V1Condition


__all__ = ("V1alpha1EvictionRequestStatus",)


class V1alpha1EvictionRequestStatus(BaseConfiguredModel):
    """EvictionRequestStatus represents the last observed status of the eviction request."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionRequestStatus"
    )

    conditions: Annotated[
        list[V1Condition],
        Field(
            description="""conditions contain information about the eviction request.

EvictionRequest specific conditions are: TargetEvicted or Failed (managed by evictionrequest-controller). - Failed means that the eviction request is no longer being processed
  by any eviction responder. This can happen if the request is canceled or if no responder
  managed to evict the target (e.g. terminate or delete a pod).
- TargetEvicted means that the target has been evicted (e.g. a pod has been terminated or deleted).

These conditions can be reset if the eviction was unsuccessful and a new Eviction intent has been submitted.

The maximum length of the conditions list is 100.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    observed_generation: Annotated[
        int | None,
        Field(
            alias="observedGeneration",
            description="""observedGeneration is EvictionRequest's .metadata.generation observed by the evictionrequest-controller. The observed generation value cannot be negative and can only be incremented. The minimum value is 1. This field is managed by evictionrequest-controller.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
