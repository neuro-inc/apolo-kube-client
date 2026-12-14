from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3ShareableCapacityStatus",)


class V1alpha3ShareableCapacityStatus(BaseConfiguredModel):
    """ShareableCapacityStatus reports aggregate amounts for a single shareable capacity key."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.ShareableCapacityStatus"
    )

    available: Annotated[
        str, Field(description="""Available is Total minus Consumed, never negative.""")
    ]

    consumed: Annotated[
        str,
        Field(description="""Consumed is the amount drawn by current allocations."""),
    ]

    name: Annotated[str, Field(description="""Name is the capacity name.""")]

    total: Annotated[
        str,
        Field(
            description="""Total is the sum of this capacity across shareable devices in the pool."""
        ),
    ]
