from typing import Annotated, ClassVar, Final

from pydantic import Field

from .base_model import BaseConfiguredModel


__all__ = ("V1beta2DeviceTaintSelector",)


class V1beta2DeviceTaintSelector(BaseConfiguredModel):
    """DeviceTaintSelector defines which device(s) a DeviceTaintRule applies to. The empty selector matches all devices. Without a selector, no devices are matched."""

    kubernetes_ref: ClassVar[Final[str]] = (
        "io.k8s.api.resource.v1beta2.DeviceTaintSelector"
    )

    device: Annotated[
        str | None,
        Field(
            description="""If device is set, only devices with that name are selected. This field corresponds to slice.spec.devices[].name.

Setting also driver and pool may be required to avoid ambiguity, but is not required.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    driver: Annotated[
        str | None,
        Field(
            description="""If driver is set, only devices from that driver are selected. This fields corresponds to slice.spec.driver.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    pool: Annotated[
        str | None,
        Field(
            description="""If pool is set, only devices in that pool are selected.

Also setting the driver name may be useful to avoid ambiguity when different drivers use the same pool name, but this is not required because selecting pools from different drivers may also be useful, for example when drivers with node-local devices use the node name as their pool name.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None
