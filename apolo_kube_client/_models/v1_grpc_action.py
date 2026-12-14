from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1GRPCAction",)


class V1GRPCAction(BaseConfiguredModel):
    """GRPCAction specifies an action involving a GRPC service."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.core.v1.GRPCAction"

    mode: Annotated[
        str | None,
        Field(
            description="""mode specifies the connection mode for the gRPC health probe. Set to "TLS" to use TLS without certificate verification. Set to "Plaintext" to use a plaintext (insecure) connection explicitly. If not specified, the probe uses a plaintext (insecure) connection.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    port: Annotated[
        int,
        Field(
            description="""Port number of the gRPC service. Number must be in the range 1 to 65535."""
        ),
    ]

    service: Annotated[
        str | None,
        Field(
            description="""Service is the name of the service to place in the gRPC HealthCheckRequest (see https://github.com/grpc/grpc/blob/master/doc/health-checking.md).

If this is not specified, the default behavior is defined by gRPC.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
