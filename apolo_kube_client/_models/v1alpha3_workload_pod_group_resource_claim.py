from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3WorkloadPodGroupResourceClaim",)


class V1alpha3WorkloadPodGroupResourceClaim(BaseConfiguredModel):
    """WorkloadPodGroupResourceClaim references a dynamic resource claim that is shared across pods in the group."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.WorkloadPodGroupResourceClaim"
    )

    name: Annotated[
        str,
        Field(
            description="""name uniquely identifies this resource claim inside the group. This field is required. It must be a DNS_LABEL."""
        ),
    ]

    resource_claim_name: Annotated[
        str | None,
        Field(
            alias="resourceClaimName",
            description="""resourceClaimName is the name of a ResourceClaim object in the same namespace. This field is optional. If it is not specified, no resource claim is used. If set, it must be a DNS subdomain.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    resource_claim_template_name: Annotated[
        str | None,
        Field(
            alias="resourceClaimTemplateName",
            description="""resourceClaimTemplateName is the name of a ResourceClaimTemplate object in the same namespace. This field is optional. If it is not specified, no resource claim template is used. If set, it must be a DNS subdomain.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
