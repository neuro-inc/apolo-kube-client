from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_condition import V1Condition
from .v1alpha1_requester import V1alpha1Requester
from .v1alpha1_responder_status import V1alpha1ResponderStatus
from .v1alpha1_target_responder import V1alpha1TargetResponder


__all__ = ("V1alpha1EvictionStatus",)


class V1alpha1EvictionStatus(BaseConfiguredModel):
    """EvictionStatus represents the last observed status of the eviction request."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionStatus"
    )

    conditions: Annotated[
        list[V1Condition],
        Field(
            description="""conditions contain information about the eviction request.

Eviction specific conditions are: TargetEvicted or Failed (managed by evictionrequest-controller). - Failed means that the eviction request is no longer being processed
  by any eviction responder. This can happen if the request is canceled or if no responder
  managed to evict the target (e.g. terminate or delete a pod).
- TargetEvicted means that the target has been evicted (e.g. a pod has been terminated or deleted).

        The maximum length of the conditions list is 100.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    observed_generation: Annotated[
        int | None,
        Field(
            alias="observedGeneration",
            description="""observedGeneration is Eviction's .metadata.generation observed by the evictionrequest-controller. The observed generation value cannot be negative and can only be incremented. The minimum value is 1. This field is managed by evictionrequest-controller.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    requesters: Annotated[
        list[V1alpha1Requester],
        Field(
            description="""requesters allow you to identify the entities, that requested the eviction of the target. If all the requesters withdraw their eviction intent, the eviction will be canceled.

The maximum length of the requesters list is 100. If this limit is exceeded, requesters with Withdrawn intent should be dropped first.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    responders: Annotated[
        list[V1alpha1ResponderStatus],
        Field(
            description="""responders represents the eviction process status of each declared responder.

The responder list should be the same length and have the same .name fields as .status.targetResponders. Only responders with .name that have Active state in .targetResponders[].state should be updated and can be mutated. First initialization of the list is allowed.

Each ResponderStatus is initialized by evictionrequest-controller and then managed by the designated responder.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    target_responders: Annotated[
        list[V1alpha1TargetResponder],
        Field(
            alias="targetResponders",
            description="""targetResponders reference responders that should eventually respond to this eviction to help with the graceful eviction of a target. These responders are selected sequentially, according to their specified priority by setting the Active state to the TargetResponder .state field. The maximum number of active responders allowed is 1. Eventually each responder can end up in an Interrupted, Canceled or, Completed state. Responders should observe these states in order to navigate their lifecycle.

If the target is a pod, the field is populated from Pod's .spec.evictionResponders. Default responders may be added to the list according to the target.

Default responders: - imperative-eviction.k8s.io/evictor responder with a priority of 100 is added to the list if the
  target is a pod. It will call the imperative Eviction API (pods/<name>/eviction subresource).
  This call may not succeed due to PodDisruptionBudgets, which may block the pod termination.
  It will update the responder message and try again with a backoff.

The maximum length of the responders list is 11. The length and keys of the list cannot change once set. This field is managed by evictionrequest-controller.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
