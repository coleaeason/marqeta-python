from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.flex import Flex
    from ..models.jit_funding_api import JitFundingApi
    from ..models.network_metadata import NetworkMetadata


T = TypeVar("T", bound="JitProgramResponse")


@_attrs_define
class JitProgramResponse:
    """Contains the gateway's information about the JIT Funding transaction.

    Attributes:
        jit_funding (JitFundingApi): Contains information about the JIT Funding load event, in which funds are loaded
            into an account.

            This object is returned if your program uses JIT Funding.
        flex (Flex | Unset): Contains information about a Flexible Credential transaction.
        network_metadata (NetworkMetadata | Unset): Contains network-related metadata for the transaction, including
            details about the card program and the card product.
            Returned if provided by the card network
    """

    jit_funding: JitFundingApi
    flex: Flex | Unset = UNSET
    network_metadata: NetworkMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        jit_funding = self.jit_funding.to_dict()

        flex: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flex, Unset):
            flex = self.flex.to_dict()

        network_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_metadata, Unset):
            network_metadata = self.network_metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jit_funding": jit_funding,
            }
        )
        if flex is not UNSET:
            field_dict["flex"] = flex
        if network_metadata is not UNSET:
            field_dict["network_metadata"] = network_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.flex import Flex
        from ..models.jit_funding_api import JitFundingApi
        from ..models.network_metadata import NetworkMetadata

        d = dict(src_dict)
        jit_funding = JitFundingApi.from_dict(d.pop("jit_funding"))

        _flex = d.pop("flex", UNSET)
        flex: Flex | Unset
        if isinstance(_flex, Unset):
            flex = UNSET
        else:
            flex = Flex.from_dict(_flex)

        _network_metadata = d.pop("network_metadata", UNSET)
        network_metadata: NetworkMetadata | Unset
        if isinstance(_network_metadata, Unset):
            network_metadata = UNSET
        else:
            network_metadata = NetworkMetadata.from_dict(_network_metadata)

        jit_program_response = cls(
            jit_funding=jit_funding,
            flex=flex,
            network_metadata=network_metadata,
        )

        jit_program_response.additional_properties = d
        return jit_program_response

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
