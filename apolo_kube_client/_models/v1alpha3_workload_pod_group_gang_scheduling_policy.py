from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3WorkloadPodGroupGangSchedulingPolicy",)


class V1alpha3WorkloadPodGroupGangSchedulingPolicy(BaseConfiguredModel):
    """WorkloadPodGroupGangSchedulingPolicy defines the parameters for gang (all-or-nothing) scheduling."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadPodGroupGangSchedulingPolicy"
    )

    min_count: Annotated[
        int | None,
        Field(
            alias="minCount",
            description="""minCount is the minimum number of pods that must be scheduled at the same time for the scheduler to admit the entire group. This field is optional. If it is not specified, the controller should inject a context-specific sane default (e.g., parallelism for a Job). If set, it must be a positive integer.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
