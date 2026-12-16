from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.chargeback_response_channel import ChargebackResponseChannel
from ..models.chargeback_response_network import ChargebackResponseNetwork
from ..models.chargeback_response_state import ChargebackResponseState
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChargebackResponse")


@_attrs_define
class ChargebackResponse:
    """Contains the chargeback object associated with this transaction if a chargeback has been initiated.

    Attributes:
        amount (float): Amount of the chargeback.
        channel (ChargebackResponseChannel): Channel the chargeback came through.
        created_time (datetime.datetime): Date and time when the chargeback was created.
            Not returned for transactions when the associated chargeback is in the `INITIATED` state.
        credit_user (bool): Whether to credit the user for the chargeback amount. Default: False.
        last_modified_time (datetime.datetime): Date and time when the chargeback was last modified.
            Not returned for transactions when the associated chargeback is in the `INITIATED` state.
        network (ChargebackResponseNetwork): Network handling the chargeback.
        state (ChargebackResponseState): State of the case.
        token (str): Unique identifier of the chargeback.
        transaction_token (str): Unique identifier of the transaction being charged back.
        currency_code (str | Unset):
        memo (str | Unset): Additional comments about the chargeback.
        network_case_id (str | Unset): Network-assigned identifier of the chargeback.
        reason_code (str | Unset): Identifies the standardized reason for the chargeback.
    """

    amount: float
    channel: ChargebackResponseChannel
    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    network: ChargebackResponseNetwork
    state: ChargebackResponseState
    token: str
    transaction_token: str
    credit_user: bool = False
    currency_code: str | Unset = UNSET
    memo: str | Unset = UNSET
    network_case_id: str | Unset = UNSET
    reason_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        channel = self.channel.value

        created_time = self.created_time.isoformat()

        credit_user = self.credit_user

        last_modified_time = self.last_modified_time.isoformat()

        network = self.network.value

        state = self.state.value

        token = self.token

        transaction_token = self.transaction_token

        currency_code = self.currency_code

        memo = self.memo

        network_case_id = self.network_case_id

        reason_code = self.reason_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "channel": channel,
                "created_time": created_time,
                "credit_user": credit_user,
                "last_modified_time": last_modified_time,
                "network": network,
                "state": state,
                "token": token,
                "transaction_token": transaction_token,
            }
        )
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if memo is not UNSET:
            field_dict["memo"] = memo
        if network_case_id is not UNSET:
            field_dict["network_case_id"] = network_case_id
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        channel = ChargebackResponseChannel(d.pop("channel"))

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        credit_user = d.pop("credit_user")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        network = ChargebackResponseNetwork(d.pop("network"))

        state = ChargebackResponseState(d.pop("state"))

        token = d.pop("token")

        transaction_token = d.pop("transaction_token")

        currency_code = d.pop("currency_code", UNSET)

        memo = d.pop("memo", UNSET)

        network_case_id = d.pop("network_case_id", UNSET)

        reason_code = d.pop("reason_code", UNSET)

        chargeback_response = cls(
            amount=amount,
            channel=channel,
            created_time=created_time,
            credit_user=credit_user,
            last_modified_time=last_modified_time,
            network=network,
            state=state,
            token=token,
            transaction_token=transaction_token,
            currency_code=currency_code,
            memo=memo,
            network_case_id=network_case_id,
            reason_code=reason_code,
        )

        chargeback_response.additional_properties = d
        return chargeback_response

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
