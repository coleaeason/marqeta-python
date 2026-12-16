from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jit_program_response import JitProgramResponse


T = TypeVar("T", bound="GatewayResponse")


@_attrs_define
class GatewayResponse:
    """Contains information from the gateway in response to a funding request.

    Attributes:
        code (str): Code received from the gateway.
        data (JitProgramResponse | Unset): Contains the gateway's information about the JIT Funding transaction.
    """

    code: str
    data: JitProgramResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jit_program_response import JitProgramResponse

        d = dict(src_dict)
        code = d.pop("code")

        _data = d.pop("data", UNSET)
        data: JitProgramResponse | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = JitProgramResponse.from_dict(_data)

        gateway_response = cls(
            code=code,
            data=data,
        )

        gateway_response.additional_properties = d
        return gateway_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
