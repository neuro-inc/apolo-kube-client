from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1_expression_warning import V1ExpressionWarning


__all__ = ("V1TypeChecking",)


class V1TypeChecking(BaseConfiguredModel):
    """TypeChecking contains results of type checking the expressions in the ValidatingAdmissionPolicy"""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.admissionregistration.v1.TypeChecking"
    )

    expression_warnings: Annotated[
        list[V1ExpressionWarning],
        Field(
            alias="expressionWarnings",
            description="""expressionWarnings contains the type checking warnings for each expression.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
