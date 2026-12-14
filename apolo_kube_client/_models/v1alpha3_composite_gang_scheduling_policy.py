from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1alpha3CompositeGangSchedulingPolicy",)


class V1alpha3CompositeGangSchedulingPolicy(BaseConfiguredModel):
    """CompositeGangSchedulingPolicy indicates that the groups belonging to the composite group should be scheduled using all-or-nothing semantics."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.scheduling.v1alpha3.CompositeGangSchedulingPolicy"
    )

    min_group_count: Annotated[
        int,
        Field(
            alias="minGroupCount",
            description="""minGroupCount is the minimum number of child groups that must be schedulable or scheduled at the same time for the scheduler to admit the entire group. It must be a positive integer.""",
        ),
    ]
