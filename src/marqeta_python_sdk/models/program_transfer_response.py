from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_detail import FeeDetail
    from ..models.jit_funding_api import JitFundingApi


T = TypeVar("T", bound="ProgramTransferResponse")


@_attrs_define
class ProgramTransferResponse:
    """Contains information about a program transfer, which moves funds from an account holder's GPA to a program funding
    source.

        Attributes:
            amount (float): Amount of program transfer.
            currency_code (str): Three-digit ISO 4217 currency code.
            transaction_token (str): Unique identifier of the transaction.
            type_token (str): Unique identifier of the program transfer type.
            business_token (str | Unset): Unique identifier of the business account holder.
                Returned if `user_token` is not specified.
            created_time (datetime.datetime | Unset): Date and time when the program transfer object was created, in UTC.
            fees (list[FeeDetail] | Unset): Contains attributes that define characteristics of one or more fees.
            jit_funding (JitFundingApi | Unset): Contains information about the JIT Funding load event, in which funds are
                loaded into an account.

                This object is returned if your program uses JIT Funding.
            memo (str | Unset): Additional description of the program transfer.
            tags (str | Unset): Comma-delimited list of tags describing the program transfer.
            token (str | Unset): Unique identifier of the program transfer.
            user_token (str | Unset): Unique identifier of the user account holder.
                Returned if `business_token` is not specified.
    """

    amount: float
    currency_code: str
    transaction_token: str
    type_token: str
    business_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    fees: list[FeeDetail] | Unset = UNSET
    jit_funding: JitFundingApi | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        transaction_token = self.transaction_token

        type_token = self.type_token

        business_token = self.business_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        jit_funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jit_funding, Unset):
            jit_funding = self.jit_funding.to_dict()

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
                "transaction_token": transaction_token,
                "type_token": type_token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if fees is not UNSET:
            field_dict["fees"] = fees
        if jit_funding is not UNSET:
            field_dict["jit_funding"] = jit_funding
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
        from ..models.fee_detail import FeeDetail
        from ..models.jit_funding_api import JitFundingApi

        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        transaction_token = d.pop("transaction_token")

        type_token = d.pop("type_token")

        business_token = d.pop("business_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _fees = d.pop("fees", UNSET)
        fees: list[FeeDetail] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = FeeDetail.from_dict(fees_item_data)

                fees.append(fees_item)

        _jit_funding = d.pop("jit_funding", UNSET)
        jit_funding: JitFundingApi | Unset
        if isinstance(_jit_funding, Unset):
            jit_funding = UNSET
        else:
            jit_funding = JitFundingApi.from_dict(_jit_funding)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        user_token = d.pop("user_token", UNSET)

        program_transfer_response = cls(
            amount=amount,
            currency_code=currency_code,
            transaction_token=transaction_token,
            type_token=type_token,
            business_token=business_token,
            created_time=created_time,
            fees=fees,
            jit_funding=jit_funding,
            memo=memo,
            tags=tags,
            token=token,
            user_token=user_token,
        )

        program_transfer_response.additional_properties = d
        return program_transfer_response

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
