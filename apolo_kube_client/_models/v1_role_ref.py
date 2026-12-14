from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1RoleRef",)


class V1RoleRef(BaseConfiguredModel):
    """RoleRef contains information that points to the role being used"""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.rbac.v1.RoleRef"

    api_group: Annotated[
        str | None,
        Field(
            alias="apiGroup",
            description="""apiGroup is the group for the resource being referenced""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    kind: Annotated[
        str, Field(description="""kind is the type of resource being referenced""")
    ]

    name: Annotated[
        str, Field(description="""name is the name of resource being referenced""")
    ]
