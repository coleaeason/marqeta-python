from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_detail import FeeDetail
    from ..models.funding import Funding
    from ..models.jit_funding_api import JitFundingApi
    from ..models.response import Response


T = TypeVar("T", bound="GpaResponse")


@_attrs_define
class GpaResponse:
    """Contains information about a GPA order, including fees, funding sources, and addresses.
    See <</core-api/gpa-orders, GPA Orders>> for more information.

        Attributes:
            amount (float): Amount funded.
            created_time (datetime.datetime): Date and time when the GPA order was created, in UTC.
            currency_code (str): Three-digit ISO 4217 currency code.
            funding (Funding): Contains funding information for the transaction, including funding amount, type, and time.
            funding_source_token (str): Unique identifier of the funding source to use for this order.
            last_modified_time (datetime.datetime): Date and time when the GPA order was last modified, in UTC.
            response (Response): Response codes and memos for account name verification, address verification, card security
                verification, and transactions.
            state (str): Current status of the funding transaction.
            token (str): Unique identifier of the GPA order.
            transaction_token (str): Unique identifier of the transaction being funded.
            business_token (str | Unset): Unique identifier of the business.

                This field is returned if it exists in the resource.
            fees (list[FeeDetail] | Unset): List of fees associated with the funding transaction.

                This array is returned if it exists in the resource.
            funding_source_address_token (str | Unset): Unique identifier of the funding source address to use for this
                order.
            gateway_message (str | Unset): Message about the status of the funding request.
                Useful for determining whether it was approved and completed successfully, declined by the gateway, or timed
                out.

                This field is returned if it exists in the resource.
            gateway_token (int | Unset): Unique identifier of the JIT Funding request and response.

                This field is returned if it exists in the resource.
            jit_funding (JitFundingApi | Unset): Contains information about the JIT Funding load event, in which funds are
                loaded into an account.

                This object is returned if your program uses JIT Funding.
            memo (str | Unset): Additional descriptive text.

                This field is returned if it exists in the resource.
            tags (str | Unset): Comma-delimited list of tags describing the GPA order.

                This field is returned if it exists in the resource.
            user_token (str | Unset): Unique identifier of the user resource.

                This field is returned if it exists in the resource.
    """

    amount: float
    created_time: datetime.datetime
    currency_code: str
    funding: Funding
    funding_source_token: str
    last_modified_time: datetime.datetime
    response: Response
    state: str
    token: str
    transaction_token: str
    business_token: str | Unset = UNSET
    fees: list[FeeDetail] | Unset = UNSET
    funding_source_address_token: str | Unset = UNSET
    gateway_message: str | Unset = UNSET
    gateway_token: int | Unset = UNSET
    jit_funding: JitFundingApi | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        funding = self.funding.to_dict()

        funding_source_token = self.funding_source_token

        last_modified_time = self.last_modified_time.isoformat()

        response = self.response.to_dict()

        state = self.state

        token = self.token

        transaction_token = self.transaction_token

        business_token = self.business_token

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        funding_source_address_token = self.funding_source_address_token

        gateway_message = self.gateway_message

        gateway_token = self.gateway_token

        jit_funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jit_funding, Unset):
            jit_funding = self.jit_funding.to_dict()

        memo = self.memo

        tags = self.tags

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "created_time": created_time,
                "currency_code": currency_code,
                "funding": funding,
                "funding_source_token": funding_source_token,
                "last_modified_time": last_modified_time,
                "response": response,
                "state": state,
                "token": token,
                "transaction_token": transaction_token,
            }
        )
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if fees is not UNSET:
            field_dict["fees"] = fees
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if gateway_message is not UNSET:
            field_dict["gateway_message"] = gateway_message
        if gateway_token is not UNSET:
            field_dict["gateway_token"] = gateway_token
        if jit_funding is not UNSET:
            field_dict["jit_funding"] = jit_funding
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_detail import FeeDetail
        from ..models.funding import Funding
        from ..models.jit_funding_api import JitFundingApi
        from ..models.response import Response

        d = dict(src_dict)
        amount = d.pop("amount")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = d.pop("currency_code")

        funding = Funding.from_dict(d.pop("funding"))

        funding_source_token = d.pop("funding_source_token")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        response = Response.from_dict(d.pop("response"))

        state = d.pop("state")

        token = d.pop("token")

        transaction_token = d.pop("transaction_token")

        business_token = d.pop("business_token", UNSET)

        _fees = d.pop("fees", UNSET)
        fees: list[FeeDetail] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = FeeDetail.from_dict(fees_item_data)

                fees.append(fees_item)

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        gateway_message = d.pop("gateway_message", UNSET)

        gateway_token = d.pop("gateway_token", UNSET)

        _jit_funding = d.pop("jit_funding", UNSET)
        jit_funding: JitFundingApi | Unset
        if isinstance(_jit_funding, Unset):
            jit_funding = UNSET
        else:
            jit_funding = JitFundingApi.from_dict(_jit_funding)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        user_token = d.pop("user_token", UNSET)

        gpa_response = cls(
            amount=amount,
            created_time=created_time,
            currency_code=currency_code,
            funding=funding,
            funding_source_token=funding_source_token,
            last_modified_time=last_modified_time,
            response=response,
            state=state,
            token=token,
            transaction_token=transaction_token,
            business_token=business_token,
            fees=fees,
            funding_source_address_token=funding_source_address_token,
            gateway_message=gateway_message,
            gateway_token=gateway_token,
            jit_funding=jit_funding,
            memo=memo,
            tags=tags,
            user_token=user_token,
        )

        gpa_response.additional_properties = d
        return gpa_response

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
