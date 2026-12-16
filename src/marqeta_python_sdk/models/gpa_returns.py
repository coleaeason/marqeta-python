from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.funding import Funding
    from ..models.jit_funding_api import JitFundingApi
    from ..models.response import Response


T = TypeVar("T", bound="GpaReturns")


@_attrs_define
class GpaReturns:
    """Contains information about a GPA unload order.

    Attributes:
        amount (float): Amount of funds returned to the funding source.
        created_time (datetime.datetime): Date and time when the GPA unload order was created, in UTC.
        funding (Funding): Contains funding information for the transaction, including funding amount, type, and time.
        funding_source_token (str): Identifies the funding source used for this order.
        last_modified_time (datetime.datetime): Date and time when the GPA unload order was last modified, in UTC.
        response (Response): Response codes and memos for account name verification, address verification, card security
            verification, and transactions.
        state (str): Current status of the GPA unload order.
        token (str): Unique identifier of the GPA unload order.
        transaction_token (str): Unique identifier of the transaction.
        funding_source_address_token (str | Unset): Identifies the funding source used for this order.
        jit_funding (JitFundingApi | Unset): Contains information about the JIT Funding load event, in which funds are
            loaded into an account.

            This object is returned if your program uses JIT Funding.
        memo (str | Unset): Additional descriptive text.
        original_order_token (str | Unset): Identifies the original GPA order.
        tags (str | Unset): Comma-delimited list of tags describing the GPA order.
    """

    amount: float
    created_time: datetime.datetime
    funding: Funding
    funding_source_token: str
    last_modified_time: datetime.datetime
    response: Response
    state: str
    token: str
    transaction_token: str
    funding_source_address_token: str | Unset = UNSET
    jit_funding: JitFundingApi | Unset = UNSET
    memo: str | Unset = UNSET
    original_order_token: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        funding = self.funding.to_dict()

        funding_source_token = self.funding_source_token

        last_modified_time = self.last_modified_time.isoformat()

        response = self.response.to_dict()

        state = self.state

        token = self.token

        transaction_token = self.transaction_token

        funding_source_address_token = self.funding_source_address_token

        jit_funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jit_funding, Unset):
            jit_funding = self.jit_funding.to_dict()

        memo = self.memo

        original_order_token = self.original_order_token

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "funding": funding,
                "funding_source_token": funding_source_token,
                "last_modified_time": last_modified_time,
                "response": response,
                "state": state,
                "token": token,
                "transaction_token": transaction_token,
            }
        )
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if jit_funding is not UNSET:
            field_dict["jit_funding"] = jit_funding
        if memo is not UNSET:
            field_dict["memo"] = memo
        if original_order_token is not UNSET:
            field_dict["original_order_token"] = original_order_token
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.funding import Funding
        from ..models.jit_funding_api import JitFundingApi
        from ..models.response import Response

        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        funding = Funding.from_dict(d.pop("funding"))

        funding_source_token = d.pop("funding_source_token")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        response = Response.from_dict(d.pop("response"))

        state = d.pop("state")

        token = d.pop("token")

        transaction_token = d.pop("transaction_token")

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        _jit_funding = d.pop("jit_funding", UNSET)
        jit_funding: JitFundingApi | Unset
        if isinstance(_jit_funding, Unset):
            jit_funding = UNSET
        else:
            jit_funding = JitFundingApi.from_dict(_jit_funding)

        memo = d.pop("memo", UNSET)

        original_order_token = d.pop("original_order_token", UNSET)

        tags = d.pop("tags", UNSET)

        gpa_returns = cls(
            amount=amount,
            created_time=created_time,
            funding=funding,
            funding_source_token=funding_source_token,
            last_modified_time=last_modified_time,
            response=response,
            state=state,
            token=token,
            transaction_token=transaction_token,
            funding_source_address_token=funding_source_address_token,
            jit_funding=jit_funding,
            memo=memo,
            original_order_token=original_order_token,
            tags=tags,
        )

        gpa_returns.additional_properties = d
        return gpa_returns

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
