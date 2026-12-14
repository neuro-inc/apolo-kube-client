from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none
from .v1alpha3_composite_pod_group_template import V1alpha3CompositePodGroupTemplate
from .v1alpha3_pod_group_template import V1alpha3PodGroupTemplate
from .v1alpha3_typed_local_object_reference import V1alpha3TypedLocalObjectReference


__all__ = ("V1alpha3WorkloadSpec",)


class V1alpha3WorkloadSpec(BaseConfiguredModel):
    """WorkloadSpec defines the desired state of a Workload."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.scheduling.v1alpha3.WorkloadSpec"

    composite_pod_group_templates: Annotated[
        list[V1alpha3CompositePodGroupTemplate],
        Field(
            alias="compositePodGroupTemplates",
            description="""compositePodGroupTemplates is the list of CompositePodGroup templates that make up the Workload. The maximum number of templates is 8. This field is immutable. Exactly one of CompositePodGroupTemplates and PodGroupTemplates must be set.

This field is used only when the CompositePodGroup feature gate is enabled.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    controller_ref: Annotated[
        V1alpha3TypedLocalObjectReference | None,
        Field(
            alias="controllerRef",
            description="""controllerRef is an optional reference to the controlling object, such as a Deployment or Job. This field is intended for use by tools like CLIs to provide a link back to the original workload definition. This field is immutable.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    pod_group_templates: Annotated[
        list[V1alpha3PodGroupTemplate],
        Field(
            alias="podGroupTemplates",
            description="""podGroupTemplates is the list of templates that make up the Workload. The maximum number of templates is 8. Templates cannot be added or removed after the workload is created. Existing templates may still be updated where their individual fields allow it. Exactly one of CompositePodGroupTemplates and PodGroupTemplates must be set.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
