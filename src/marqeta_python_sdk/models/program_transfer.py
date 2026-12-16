from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_model import FeeModel


T = TypeVar("T", bound="ProgramTransfer")


@_attrs_define
class ProgramTransfer:
    """
    Attributes:
        amount (float): Amount of program transfer.
        currency_code (str): Three-digit ISO 4217 currency code.
        type_token (str): Unique identifier of the program transfer type.

            Send a `GET` request to `/programtransfers/types` to retrieve program transfer type tokens.
        business_token (str | Unset): Unique identifier of the business.
            Pass either a `business_token` or a `user_token`, not both.

            Send a `GET` request to `/businesses` to retrieve business tokens.
        fees (list[FeeModel] | Unset): Contains attributes that define characteristics of one or more fees.
            This array is returned in the response when it is included in the request.
        memo (str | Unset): Memo or note describing the program transfer.
        tags (str | Unset): Comma-delimited list of tags describing the program transfer.
        token (str | Unset): Unique identifier of the program transfer.

            If you do not include a token, the system will generate one automatically.
            This token is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
        user_token (str | Unset): Unique identifier of the user.
            Pass either a `user_token` or a `business_token`, not both.

            Send a `GET` request to `/users` to retrieve business tokens.
    """

    amount: float
    currency_code: str
    type_token: str
    business_token: str | Unset = UNSET
    fees: list[FeeModel] | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        type_token = self.type_token

        business_token = self.business_token

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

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
                "type_token": type_token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if fees is not UNSET:
            field_dict["fees"] = fees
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

        type_token = d.pop("type_token")

        business_token = d.pop("business_token", UNSET)

        _fees = d.pop("fees", UNSET)
        fees: list[FeeModel] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = FeeModel.from_dict(fees_item_data)

                fees.append(fees_item)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        program_transfer = cls(
            amount=amount,
            currency_code=currency_code,
            type_token=type_token,
            business_token=business_token,
            fees=fees,
            memo=memo,
            tags=tags,
            token=token,
            user_token=user_token,
        )

        program_transfer.additional_properties = d
        return program_transfer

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
