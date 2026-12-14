from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel
from .v1_group_resource import V1GroupResource


__all__ = ("V1beta1StorageVersionMigrationSpec",)


class V1beta1StorageVersionMigrationSpec(BaseConfiguredModel):
    """Spec of the storage version migration."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.storagemigration.v1beta1.StorageVersionMigrationSpec"
    )

    resource: Annotated[
        V1GroupResource,
        Field(
            description="""The resource that is being migrated. The migrator sends requests to the endpoint serving the resource. Immutable."""
        ),
    ]
