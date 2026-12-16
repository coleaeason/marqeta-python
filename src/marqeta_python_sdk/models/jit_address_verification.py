from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_verification_source import AddressVerificationSource
    from ..models.avs_information import AvsInformation


T = TypeVar("T", bound="JitAddressVerification")


@_attrs_define
class JitAddressVerification:
    """Contains address verification data used to make JIT Funding decisions.

    Attributes:
        gateway (AddressVerificationSource | Unset): Contains address verification data consisting of address data
            entered by the cardholder, address data held by the Marqeta platform, and an assertion by the Marqeta platform
            as to whether the two sets of data match.
        issuer (AddressVerificationSource | Unset): Contains address verification data consisting of address data
            entered by the cardholder, address data held by the Marqeta platform, and an assertion by the Marqeta platform
            as to whether the two sets of data match.
        request (AvsInformation | Unset): Contains address verification information.
    """

    gateway: AddressVerificationSource | Unset = UNSET
    issuer: AddressVerificationSource | Unset = UNSET
    request: AvsInformation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gateway: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gateway, Unset):
            gateway = self.gateway.to_dict()

        issuer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.issuer, Unset):
            issuer = self.issuer.to_dict()

        request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.request, Unset):
            request = self.request.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if request is not UNSET:
            field_dict["request"] = request

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_verification_source import AddressVerificationSource
        from ..models.avs_information import AvsInformation

        d = dict(src_dict)
        _gateway = d.pop("gateway", UNSET)
        gateway: AddressVerificationSource | Unset
        if isinstance(_gateway, Unset):
            gateway = UNSET
        else:
            gateway = AddressVerificationSource.from_dict(_gateway)

        _issuer = d.pop("issuer", UNSET)
        issuer: AddressVerificationSource | Unset
        if isinstance(_issuer, Unset):
            issuer = UNSET
        else:
            issuer = AddressVerificationSource.from_dict(_issuer)

        _request = d.pop("request", UNSET)
        request: AvsInformation | Unset
        if isinstance(_request, Unset):
            request = UNSET
        else:
            request = AvsInformation.from_dict(_request)

        jit_address_verification = cls(
            gateway=gateway,
            issuer=issuer,
            request=request,
        )

        jit_address_verification.additional_properties = d
        return jit_address_verification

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
