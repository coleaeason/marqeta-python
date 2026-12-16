from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_fee_req_subtype import AccountFeeReqSubtype
from ..models.account_fee_req_type import AccountFeeReqType
from ..models.currency_code import CurrencyCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountFeeReq")


@_attrs_define
class AccountFeeReq:
    """Contains information relevant to creating an account fee.

    Attributes:
        amount (float): Amount of the fee.

            Value must be positive.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        type_ (AccountFeeReqType): Type of the fee.
        description (str | Unset): Description of the fee.
        subtype (AccountFeeReqSubtype | Unset): Subtype of the fee. Required if fee type is ACCOUNT_FEE that can have
            ACCOUNT_OPENING_FEE or UPGRADE_FEE subtypes.
        token (str | Unset): Unique identifier of the fee.
    """

    amount: float
    currency_code: CurrencyCode
    type_: AccountFeeReqType
    description: str | Unset = UNSET
    subtype: AccountFeeReqSubtype | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code.value

        type_ = self.type_.value

        description = self.description

        subtype: str | Unset = UNSET
        if not isinstance(self.subtype, Unset):
            subtype = self.subtype.value

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if subtype is not UNSET:
            field_dict["subtype"] = subtype
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = CurrencyCode(d.pop("currency_code"))

        type_ = AccountFeeReqType(d.pop("type"))

        description = d.pop("description", UNSET)

        _subtype = d.pop("subtype", UNSET)
        subtype: AccountFeeReqSubtype | Unset
        if isinstance(_subtype, Unset):
            subtype = UNSET
        else:
            subtype = AccountFeeReqSubtype(_subtype)

        token = d.pop("token", UNSET)

        account_fee_req = cls(
            amount=amount,
            currency_code=currency_code,
            type_=type_,
            description=description,
            subtype=subtype,
            token=token,
        )

        account_fee_req.additional_properties = d
        return account_fee_req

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
