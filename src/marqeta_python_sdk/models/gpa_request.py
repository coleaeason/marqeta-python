from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_model import FeeModel


T = TypeVar("T", bound="GpaRequest")


@_attrs_define
class GpaRequest:
    """
    Attributes:
        amount (float):
        currency_code (str):
        funding_source_token (str):
        business_token (str | Unset): Required if 'user_token' is null
        fees (list[FeeModel] | Unset):
        funding_source_address_token (str | Unset):
        memo (str | Unset):
        tags (str | Unset):
        token (str | Unset):
        user_token (str | Unset): Required if 'business_token' is null
    """

    amount: float
    currency_code: str
    funding_source_token: str
    business_token: str | Unset = UNSET
    fees: list[FeeModel] | Unset = UNSET
    funding_source_address_token: str | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        funding_source_token = self.funding_source_token

        business_token = self.business_token

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        funding_source_address_token = self.funding_source_address_token

        memo = self.memo

        tags = self.tags

        token = self.token

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "funding_source_token": funding_source_token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if fees is not UNSET:
            field_dict["fees"] = fees
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_model import FeeModel

        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        funding_source_token = d.pop("funding_source_token")

        business_token = d.pop("business_token", UNSET)

        _fees = d.pop("fees", UNSET)
        fees: list[FeeModel] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = FeeModel.from_dict(fees_item_data)

                fees.append(fees_item)

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        gpa_request = cls(
            amount=amount,
            currency_code=currency_code,
            funding_source_token=funding_source_token,
            business_token=business_token,
            fees=fees,
            funding_source_address_token=funding_source_address_token,
            memo=memo,
            tags=tags,
            token=token,
            user_token=user_token,
        )

        gpa_request.additional_properties = d
        return gpa_request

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
