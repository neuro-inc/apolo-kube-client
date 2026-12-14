from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3PodGroupResourceClaim",)


class V1alpha3PodGroupResourceClaim(BaseConfiguredModel):
    """PodGroupResourceClaim references exactly one ResourceClaim, either directly or by naming a ResourceClaimTemplate which is then turned into a ResourceClaim for the PodGroup.

    It adds a name to it that uniquely identifies the ResourceClaim inside the PodGroup. Pods that need access to the ResourceClaim define a matching reference in its own Spec.ResourceClaims. The Pod's claim must match all fields of the PodGroup's claim exactly."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.PodGroupResourceClaim"
    )

    name: Annotated[
        str,
        Field(
            description="""name uniquely identifies this resource claim inside the PodGroup. This must be a DNS_LABEL."""
        ),
    ]

    resource_claim_name: Annotated[
        str | None,
        Field(
            alias="resourceClaimName",
            description="""resourceClaimName is the name of a ResourceClaim object in the same namespace as this PodGroup. The ResourceClaim will be reserved for the PodGroup instead of its individual pods.

Exactly one of ResourceClaimName and ResourceClaimTemplateName must be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    resource_claim_template_name: Annotated[
        str | None,
        Field(
            alias="resourceClaimTemplateName",
            description="""resourceClaimTemplateName is the name of a ResourceClaimTemplate object in the same namespace as this PodGroup.

The template will be used to create a new ResourceClaim, which will be bound to this PodGroup. When this PodGroup is deleted, the ResourceClaim will also be deleted. The PodGroup name and resource name, along with a generated component, will be used to form a unique name for the ResourceClaim, which will be recorded in podgroup.status.resourceClaimStatuses.

This field is immutable and no changes will be made to the corresponding ResourceClaim by the control plane after creating the ResourceClaim.

Exactly one of ResourceClaimName and ResourceClaimTemplateName must be set.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
