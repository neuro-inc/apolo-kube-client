from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1alpha1_eviction_request_target import V1alpha1EvictionRequestTarget


__all__ = ("V1alpha1EvictionRequestSpec",)


class V1alpha1EvictionRequestSpec(BaseConfiguredModel):
    """EvictionRequestSpec is a specification of an EvictionRequest."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.EvictionRequestSpec"
    )

    intent: Annotated[
        str,
        Field(
            description="""intent specifies the action that should be taken for the specified target.

- Eviction means that the requester is interested in the eviction of the target. - Withdrawn means that the requester is no longer interested in the eviction of the target.
  If all requesters' intents are withdrawn for a common target, the eviction will be canceled.
  Cancellation consequences:
  - Inactive responders will never run.
  - Active responders are expected to cancel the eviction.
  - Completed or Interrupted responders should not take any action."""
        ),
    ]

    requester: Annotated[
        str,
        Field(
            description="""requester allows you to identify the entity, that requested the eviction of the target.

It must be a valid domain-prefixed key (such as "acme.io/foo"). Domain names *.k8s.io and *.kubernetes.io are reserved. This field is required and immutable."""
        ),
    ]

    target: Annotated[
        V1alpha1EvictionRequestTarget,
        Field(
            description="""target contains a reference to an object (e.g. a pod) that should be evicted. This field is required and immutable."""
        ),
    ]
