from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_condition import V1Condition
from .v1alpha3_pod_group_resource_claim_status import (
    V1alpha3PodGroupResourceClaimStatus,
)


__all__ = ("V1alpha3PodGroupStatus",)


class V1alpha3PodGroupStatus(BaseConfiguredModel):
    """PodGroupStatus represents information about the status of a pod group."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.PodGroupStatus"
    )

    conditions: Annotated[
        list[V1Condition],
        Field(
            description="""conditions represent the latest observations of the PodGroup's state.

Known condition types: - "PodGroupInitiallyScheduled": Indicates whether the scheduling requirement has been satisfied. Once this condition transitions to True, it serves as a terminal state and will never revert to False, even if pods are subsequently evicted and group constraints are no longer met. - "DisruptionTarget": Indicates whether the PodGroup is about to be terminated
  due to disruption such as preemption.

Known reasons for the PodGroupInitiallyScheduled condition: - "Unschedulable": The PodGroup cannot be scheduled due to resource constraints,
  affinity/anti-affinity rules, or insufficient capacity for the gang.
- "SchedulerError": The PodGroup cannot be scheduled due to some internal error
  that happened during scheduling, for example due to nodeAffinity parsing errors.

Known reasons for the DisruptionTarget condition: - "PreemptionByScheduler": The PodGroup was preempted by the scheduler to make room for
  higher-priority PodGroups or Pods.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    resource_claim_statuses: Annotated[
        list[V1alpha3PodGroupResourceClaimStatus],
        Field(
            alias="resourceClaimStatuses",
            description="""resourceClaimStatuses is status of resource claims.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
