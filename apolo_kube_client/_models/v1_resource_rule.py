from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none


__all__ = ("V1ResourceRule",)


class V1ResourceRule(BaseConfiguredModel):
    """ResourceRule is the list of actions the subject is allowed to perform on resources. The list ordering isn't significant, may contain duplicates, and possibly be incomplete."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.authorization.v1.ResourceRule"

    api_groups: Annotated[
        list[str],
        Field(
            alias="apiGroups",
            description="""apiGroups is the name of the APIGroup that contains the resources.  If multiple API groups are specified, any action requested against one of the enumerated resources in any API group will be allowed.  "*" means all.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    resource_names: Annotated[
        list[str],
        Field(
            alias="resourceNames",
            description="""resourceNames is an optional white list of names that the rule applies to.  An empty set means that everything is allowed.  "*" means all.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    resources: Annotated[
        list[str],
        Field(
            description="""resources is a list of resources this rule applies to.  "*" means all in the specified apiGroups.
 "*/foo" represents the subresource 'foo' for all resources in the specified apiGroups.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    verbs: Annotated[
        list[str],
        Field(
            description="""verbs is a list of kubernetes resource API verbs, like: get, list, watch, create, update, delete, proxy.  "*" means all."""
        ),
    ]
