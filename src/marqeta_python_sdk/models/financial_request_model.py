from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_acceptor_model import CardAcceptorModel
    from ..models.transaction_options import TransactionOptions
    from ..models.webhook import Webhook


T = TypeVar("T", bound="FinancialRequestModel")


@_attrs_define
class FinancialRequestModel:
    """
    Attributes:
        amount (float):
        card_acceptor (CardAcceptorModel):
        card_token (str):
        mid (str):
        cash_back_amount (float | Unset):
        is_pre_auth (bool | Unset):  Default: False.
        pin (str | Unset):
        transaction_options (TransactionOptions | Unset):
        webhook (Webhook | Unset):
    """

    amount: float
    card_acceptor: CardAcceptorModel
    card_token: str
    mid: str
    cash_back_amount: float | Unset = UNSET
    is_pre_auth: bool | Unset = False
    pin: str | Unset = UNSET
    transaction_options: TransactionOptions | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        card_acceptor = self.card_acceptor.to_dict()

        card_token = self.card_token

        mid = self.mid

        cash_back_amount = self.cash_back_amount

        is_pre_auth = self.is_pre_auth

        pin = self.pin

        transaction_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_options, Unset):
            transaction_options = self.transaction_options.to_dict()

        webhook: dict[str, Any] | Unset = UNSET
        if not isinstance(self.webhook, Unset):
            webhook = self.webhook.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "card_acceptor": card_acceptor,
                "card_token": card_token,
                "mid": mid,
            }
        )
        if cash_back_amount is not UNSET:
            field_dict["cash_back_amount"] = cash_back_amount
        if is_pre_auth is not UNSET:
            field_dict["is_pre_auth"] = is_pre_auth
        if pin is not UNSET:
            field_dict["pin"] = pin
        if transaction_options is not UNSET:
            field_dict["transaction_options"] = transaction_options
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_acceptor_model import CardAcceptorModel
        from ..models.transaction_options import TransactionOptions
        from ..models.webhook import Webhook

        d = dict(src_dict)
        amount = d.pop("amount")

        card_acceptor = CardAcceptorModel.from_dict(d.pop("card_acceptor"))

        card_token = d.pop("card_token")

        mid = d.pop("mid")

        cash_back_amount = d.pop("cash_back_amount", UNSET)

        is_pre_auth = d.pop("is_pre_auth", UNSET)

        pin = d.pop("pin", UNSET)

        _transaction_options = d.pop("transaction_options", UNSET)
        transaction_options: TransactionOptions | Unset
        if isinstance(_transaction_options, Unset):
            transaction_options = UNSET
        else:
            transaction_options = TransactionOptions.from_dict(_transaction_options)

        _webhook = d.pop("webhook", UNSET)
        webhook: Webhook | Unset
        if isinstance(_webhook, Unset):
            webhook = UNSET
        else:
            webhook = Webhook.from_dict(_webhook)

        financial_request_model = cls(
            amount=amount,
            card_acceptor=card_acceptor,
            card_token=card_token,
            mid=mid,
            cash_back_amount=cash_back_amount,
            is_pre_auth=is_pre_auth,
            pin=pin,
            transaction_options=transaction_options,
            webhook=webhook,
        )

        financial_request_model.additional_properties = d
        return financial_request_model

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
