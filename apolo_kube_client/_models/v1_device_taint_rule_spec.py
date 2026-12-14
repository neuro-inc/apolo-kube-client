from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _default_if_none
from .v1_device_taint import V1DeviceTaint
from .v1_device_taint_selector import V1DeviceTaintSelector


__all__ = ("V1DeviceTaintRuleSpec",)


class V1DeviceTaintRuleSpec(BaseConfiguredModel):
    """DeviceTaintRuleSpec specifies the selector and one taint."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.resource.v1.DeviceTaintRuleSpec"

    device_selector: Annotated[
        V1DeviceTaintSelector,
        Field(
            alias="deviceSelector",
            description="""DeviceSelector defines which device(s) the taint is applied to. All selector criteria must be satisfied for a device to match. The empty selector matches all devices. Without a selector, no devices are matches.""",
            exclude_if=lambda v: not v.__pydantic_fields_set__,
        ),
        BeforeValidator(_default_if_none(V1DeviceTaintSelector)),
    ] = V1DeviceTaintSelector()

    taint: Annotated[
        V1DeviceTaint,
        Field(description="""The taint that gets applied to matching devices."""),
    ]
