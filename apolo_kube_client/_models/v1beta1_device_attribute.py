from typing import Annotated, ClassVar, Final

from pydantic import BeforeValidator, Field

from .base_model import BaseConfiguredModel
from .utils import _collection_if_none


__all__ = ("V1beta1DeviceAttribute",)


class V1beta1DeviceAttribute(BaseConfiguredModel):
    """DeviceAttribute must have exactly one field set."""

    kubernetes_ref: ClassVar[Final[str]] = "io.k8s.api.resource.v1beta1.DeviceAttribute"

    bool_: Annotated[
        bool | None,
        Field(
            alias="bool",
            description="""BoolValue is a true/false value.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    bools: Annotated[
        list[bool],
        Field(
            description="""BoolValues is a non-empty list of true/false values.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    int_: Annotated[
        int | None,
        Field(
            alias="int",
            description="""IntValue is a number.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    ints: Annotated[
        list[int],
        Field(
            description="""IntValues is a non-empty list of numbers.

This is an alpha field and requires enabling the DRAListTypeAttributes feature gate.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    string: Annotated[
        str | None,
        Field(
            description="""StringValue is a string. Must not be longer than 64 characters.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    strings: Annotated[
        list[str],
        Field(
            description="""StringValues is a non-empty list of strings. Each string must not be longer than 64 characters.

This is an alpha field and requires enabling the DRAListTypeAttributes feature gate.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []

    version: Annotated[
        str | None,
        Field(
            description="""VersionValue is a semantic version according to semver.org spec 2.0.0. Must not be longer than 64 characters.""",
            exclude_if=lambda v: v is None,
        ),
    ] = None

    versions: Annotated[
        list[str],
        Field(
            description="""VersionValues is a non-empty list of semantic versions according to semver.org spec 2.0.0. Each version string must not be longer than 64 characters.

This is an alpha field and requires enabling the DRAListTypeAttributes feature gate.""",
            exclude_if=lambda v: v == [],
        ),
        BeforeValidator(_collection_if_none("[]")),
    ] = []
