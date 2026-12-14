from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1ShardInfo",)


class V1ShardInfo(BaseConfiguredModel):
    """ShardInfo describes the shard selector that was applied to produce a list response. Its presence on a list response indicates the list is a filtered subset."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.apimachinery.pkg.apis.meta.v1.ShardInfo"
    )

    selector: Annotated[
        str,
        Field(
            description="""selector is the shard selector string from the request, echoed back so clients can verify which shard they received and merge responses from multiple shards."""
        ),
    ]
