from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.withdrawal_request_model_account_type import WithdrawalRequestModelAccountType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_acceptor_model import CardAcceptorModel
    from ..models.webhook import Webhook


T = TypeVar("T", bound="WithdrawalRequestModel")


@_attrs_define
class WithdrawalRequestModel:
    """
    Attributes:
        amount (float):
        card_token (str):
        mid (str):
        account_type (WithdrawalRequestModelAccountType | Unset):
        card_acceptor (CardAcceptorModel | Unset):
        pin (str | Unset):
        webhook (Webhook | Unset):
    """

    amount: float
    card_token: str
    mid: str
    account_type: WithdrawalRequestModelAccountType | Unset = UNSET
    card_acceptor: CardAcceptorModel | Unset = UNSET
    pin: str | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        card_token = self.card_token

        mid = self.mid

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type.value

        card_acceptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_acceptor, Unset):
            card_acceptor = self.card_acceptor.to_dict()

        pin = self.pin

        webhook: dict[str, Any] | Unset = UNSET
        if not isinstance(self.webhook, Unset):
            webhook = self.webhook.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "card_token": card_token,
                "mid": mid,
            }
        )
        if account_type is not UNSET:
            field_dict["account_type"] = account_type
        if card_acceptor is not UNSET:
            field_dict["card_acceptor"] = card_acceptor
        if pin is not UNSET:
            field_dict["pin"] = pin
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_acceptor_model import CardAcceptorModel
        from ..models.webhook import Webhook

        d = dict(src_dict)
        amount = d.pop("amount")

        card_token = d.pop("card_token")

        mid = d.pop("mid")

        _account_type = d.pop("account_type", UNSET)
        account_type: WithdrawalRequestModelAccountType | Unset
        if isinstance(_account_type, Unset):
            account_type = UNSET
        else:
            account_type = WithdrawalRequestModelAccountType(_account_type)

        _card_acceptor = d.pop("card_acceptor", UNSET)
        card_acceptor: CardAcceptorModel | Unset
        if isinstance(_card_acceptor, Unset):
            card_acceptor = UNSET
        else:
            card_acceptor = CardAcceptorModel.from_dict(_card_acceptor)

        pin = d.pop("pin", UNSET)

        _webhook = d.pop("webhook", UNSET)
        webhook: Webhook | Unset
        if isinstance(_webhook, Unset):
            webhook = UNSET
        else:
            webhook = Webhook.from_dict(_webhook)

        withdrawal_request_model = cls(
            amount=amount,
            card_token=card_token,
            mid=mid,
            account_type=account_type,
            card_acceptor=card_acceptor,
            pin=pin,
            webhook=webhook,
        )

        withdrawal_request_model.additional_properties = d
        return withdrawal_request_model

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
