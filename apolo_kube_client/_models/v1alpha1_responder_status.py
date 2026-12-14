from datetime import datetime
from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha1ResponderStatus",)


class V1alpha1ResponderStatus(BaseConfiguredModel):
    """ResponderStatus represents the last observed status of the eviction process of the responder. It should be only updated by the designated responder whose name is .name field."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.lifecycle.v1alpha1.ResponderStatus"
    )

    completion_time: Annotated[
        datetime | None,
        Field(
            alias="completionTime",
            description="""completionTime tracks the time at which the Responder stopped processing the eviction request. Completion means that the responders has either fully or partially completed the eviction process, which may have resulted in target eviction (e.g. pod termination). It should reflect the present time when set. This field becomes immutable once set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    expected_completion_time: Annotated[
        datetime | None,
        Field(
            alias="expectedCompletionTime",
            description="""expectedCompletionTime is the time at which the eviction process step is expected to end for the responder. The time cannot be set to the past. May be omitted if no estimate can be made.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    heartbeat_time: Annotated[
        datetime | None,
        Field(
            alias="heartbeatTime",
            description="""heartbeatTime is the last time at which the eviction process was reported to be in progress by the responder. It should reflect the present time when set. Responders should avoid heartbeats more frequent than 20 seconds to avoid overloading the control-plane.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    message: Annotated[
        str | None,
        Field(
            description="""message provides human-readable details about the state of the responder and the eviction process. Maximum length is 4000 characters.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    name: Annotated[
        str,
        Field(
            description="""name allows you to identify the responder reacting to the Eviction.

It must be a valid domain-prefixed key (such as "acme.io/foo"). This field is initialized by Kubernetes and must be unique for each responder. This field is required."""
        ),
    ]

    start_time: Annotated[
        datetime | None,
        Field(
            alias="startTime",
            description="""startTime tracks the time at which this responder was designated as active and should start processing the eviction request. It should reflect the present time when set. This field is initialized by Kubernetes when this responder becomes active. This field becomes immutable once set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
