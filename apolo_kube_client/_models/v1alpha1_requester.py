from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha1Requester",)


class V1alpha1Requester(BaseConfiguredModel):
    """Requester allows you to identify the entity, that requested the eviction of the target."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.lifecycle.v1alpha1.Requester"

    intent: Annotated[
        str,
        Field(
            description="""intent specifies the action that should be taken for the specified target.

- Eviction means that the requester is interested in the eviction of the target. - Withdrawn means that the requester is no longer interested in the eviction of the target.
  If all requesters' intents are withdrawn, the eviction will be canceled.
  Cancellation consequences:
  - Inactive responders will never run.
  - Active responders are expected to cancel the eviction.
  - Completed or Interrupted responders should not take any action."""
        ),
    ]

    name: Annotated[
        str,
        Field(
            description="""name allows you to identify the entity, that requested the eviction of the target.

It must be a valid domain-prefixed key (such as "acme.io/foo"). This field must be unique for each requester. This field is required."""
        ),
    ]
