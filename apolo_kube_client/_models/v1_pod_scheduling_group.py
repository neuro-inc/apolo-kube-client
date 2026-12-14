from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1PodSchedulingGroup",)


class V1PodSchedulingGroup(BaseConfiguredModel):
    """PodSchedulingGroup identifies the runtime scheduling group instance that a Pod belongs to. The scheduler uses this information to apply workload-aware scheduling semantics. Exactly one field must be specified."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.PodSchedulingGroup"

    pod_group_name: Annotated[
        str | None,
        Field(
            alias="podGroupName",
            description="""PodGroupName specifies the name of the standalone PodGroup object that represents the runtime instance of this group. Must be a DNS subdomain.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
