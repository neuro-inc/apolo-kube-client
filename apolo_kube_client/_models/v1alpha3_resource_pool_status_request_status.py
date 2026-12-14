from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_condition import V1Condition
from .v1alpha3_pool_status import V1alpha3PoolStatus


__all__ = ("V1alpha3ResourcePoolStatusRequestStatus",)


class V1alpha3ResourcePoolStatusRequestStatus(BaseConfiguredModel):
    """ResourcePoolStatusRequestStatus contains the calculated pool status information."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1alpha3.ResourcePoolStatusRequestStatus"
    )

    conditions: Annotated[
        list[V1Condition],
        Field(
            description="""Conditions provide information about the state of the request. A condition with type=Complete or type=Failed will always be set when the status is populated.

Known condition types: - "Complete": True when the request has been processed successfully - "Failed": True when the request could not be processed""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    pool_count: Annotated[
        int,
        Field(
            alias="poolCount",
            description="""PoolCount is the total number of pools that matched the filter criteria, regardless of truncation. This helps users understand how many pools exist even when the response is truncated. A value of 0 means no pools matched the filter criteria.""",
        ),
    ]

    pools: Annotated[
        list[V1alpha3PoolStatus],
        Field(
            description="""Pools contains the first `spec.limit` matching pools, sorted by driver then pool name. If `len(pools) < poolCount`, the list was truncated. When omitted, no pools matched the request filters.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
