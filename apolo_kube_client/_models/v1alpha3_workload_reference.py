from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3WorkloadReference",)


class V1alpha3WorkloadReference(BaseConfiguredModel):
    """WorkloadReference references the Workload object together with the template that was used to create a particular PodGroup."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadReference"
    )

    template_name: Annotated[
        str,
        Field(
            alias="templateName",
            description="""templateName is the name of a template within the Workload object that was used to create a pod group. It must be a DNS label. This field is required.""",
        ),
    ]

    workload_name: Annotated[
        str,
        Field(
            alias="workloadName",
            description="""workloadName is the name of the Workload object that contains a template that was used when creating a pod group. It must be a DNS name. This field is required.""",
        ),
    ]
