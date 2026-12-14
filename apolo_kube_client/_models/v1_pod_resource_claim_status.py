from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1PodResourceClaimStatus",)


class V1PodResourceClaimStatus(BaseConfiguredModel):
    """PodResourceClaimStatus is stored in the PodStatus for each PodResourceClaim which references a ResourceClaimTemplate. It stores the generated name for the corresponding ResourceClaim."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.PodResourceClaimStatus"

    name: Annotated[
        str,
        Field(
            description="""Name uniquely identifies this resource claim inside the pod. This must match the name of an entry in pod.spec.resourceClaims, which implies that the string must be a DNS_LABEL."""
        ),
    ]

    resource_claim_name: Annotated[
        str | None,
        Field(
            alias="resourceClaimName",
            description="""ResourceClaimName is the name of the ResourceClaim that was generated for the Pod in the namespace of the Pod.

When the DRAWorkloadResourceClaims feature is enabled and the corresponding PodResourceClaim matches a PodGroupResourceClaim made by the Pod's PodGroup, then this is the name of the ResourceClaim generated and reserved for the PodGroup.

If this is unset, then generating a ResourceClaim was not necessary. The pod.spec.resourceClaims entry can be ignored in this case.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
