from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_name_verification_source import AccountNameVerificationSource
    from ..models.ani_information import AniInformation


T = TypeVar("T", bound="JitAccountNameVerification")


@_attrs_define
class JitAccountNameVerification:
    """Contains account name verification data used to make JIT Funding decisions from one of the following objects:

    * The `gateway` object, which contains account name verification data from your JIT Funding gateway.
    * The `issuer` object, which contains account name verification data from the Marqeta platform.
    * The `request` object, which contains account name verification data as it appears in a JIT Funding request.

        Attributes:
            gateway (AccountNameVerificationSource | Unset): Contains account name verification data used to make JIT
                Funding decisions.
            issuer (AccountNameVerificationSource | Unset): Contains account name verification data used to make JIT Funding
                decisions.
            request (AniInformation | Unset): Contains account name verification data used to make JIT Funding decisions.
    """

    gateway: AccountNameVerificationSource | Unset = UNSET
    issuer: AccountNameVerificationSource | Unset = UNSET
    request: AniInformation | Unset = UNSET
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
        from ..models.account_name_verification_source import AccountNameVerificationSource
        from ..models.ani_information import AniInformation

        d = dict(src_dict)
        _gateway = d.pop("gateway", UNSET)
        gateway: AccountNameVerificationSource | Unset
        if isinstance(_gateway, Unset):
            gateway = UNSET
        else:
            gateway = AccountNameVerificationSource.from_dict(_gateway)

        _issuer = d.pop("issuer", UNSET)
        issuer: AccountNameVerificationSource | Unset
        if isinstance(_issuer, Unset):
            issuer = UNSET
        else:
            issuer = AccountNameVerificationSource.from_dict(_issuer)

        _request = d.pop("request", UNSET)
        request: AniInformation | Unset
        if isinstance(_request, Unset):
            request = UNSET
        else:
            request = AniInformation.from_dict(_request)

        jit_account_name_verification = cls(
            gateway=gateway,
            issuer=issuer,
            request=request,
        )

        jit_account_name_verification.additional_properties = d
        return jit_account_name_verification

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
