from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _default_if_none
from .v1_user_info import V1UserInfo


__all__ = ("V1SelfSubjectReviewStatus",)


class V1SelfSubjectReviewStatus(BaseConfiguredModel):
    """SelfSubjectReviewStatus is filled by the kube-apiserver and sent back to a user."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.authentication.v1.SelfSubjectReviewStatus"
    )

    user_info: Annotated[
        V1UserInfo,
        Field(
            alias="userInfo",
            description="""userInfo is a set of attributes belonging to the user making this request.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1UserInfo)),
    ] = V1UserInfo()
