from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.orignalcredit_request_model_type import OrignalcreditRequestModelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_acceptor_model import CardAcceptorModel
    from ..models.original_credit_sender_data import OriginalCreditSenderData
    from ..models.webhook import Webhook


T = TypeVar("T", bound="OrignalcreditRequestModel")


@_attrs_define
class OrignalcreditRequestModel:
    """
    Attributes:
        amount (float):
        card_token (str):
        mid (str):
        type_ (OrignalcreditRequestModelType):
        card_acceptor (CardAcceptorModel | Unset):
        screening_score (str | Unset):
        sender_data (OriginalCreditSenderData | Unset):
        transaction_purpose (str | Unset):
        webhook (Webhook | Unset):
    """

    amount: float
    card_token: str
    mid: str
    type_: OrignalcreditRequestModelType
    card_acceptor: CardAcceptorModel | Unset = UNSET
    screening_score: str | Unset = UNSET
    sender_data: OriginalCreditSenderData | Unset = UNSET
    transaction_purpose: str | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        card_token = self.card_token

        mid = self.mid

        type_ = self.type_.value

        card_acceptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_acceptor, Unset):
            card_acceptor = self.card_acceptor.to_dict()

        screening_score = self.screening_score

        sender_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sender_data, Unset):
            sender_data = self.sender_data.to_dict()

        transaction_purpose = self.transaction_purpose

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
                "type": type_,
            }
        )
        if card_acceptor is not UNSET:
            field_dict["card_acceptor"] = card_acceptor
        if screening_score is not UNSET:
            field_dict["screening_score"] = screening_score
        if sender_data is not UNSET:
            field_dict["sender_data"] = sender_data
        if transaction_purpose is not UNSET:
            field_dict["transactionPurpose"] = transaction_purpose
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_acceptor_model import CardAcceptorModel
        from ..models.original_credit_sender_data import OriginalCreditSenderData
        from ..models.webhook import Webhook

        d = dict(src_dict)
        amount = d.pop("amount")

        card_token = d.pop("card_token")

        mid = d.pop("mid")

        type_ = OrignalcreditRequestModelType(d.pop("type"))

        _card_acceptor = d.pop("card_acceptor", UNSET)
        card_acceptor: CardAcceptorModel | Unset
        if isinstance(_card_acceptor, Unset):
            card_acceptor = UNSET
        else:
            card_acceptor = CardAcceptorModel.from_dict(_card_acceptor)

        screening_score = d.pop("screening_score", UNSET)

        _sender_data = d.pop("sender_data", UNSET)
        sender_data: OriginalCreditSenderData | Unset
        if isinstance(_sender_data, Unset):
            sender_data = UNSET
        else:
            sender_data = OriginalCreditSenderData.from_dict(_sender_data)

        transaction_purpose = d.pop("transactionPurpose", UNSET)

        _webhook = d.pop("webhook", UNSET)
        webhook: Webhook | Unset
        if isinstance(_webhook, Unset):
            webhook = UNSET
        else:
            webhook = Webhook.from_dict(_webhook)

        orignalcredit_request_model = cls(
            amount=amount,
            card_token=card_token,
            mid=mid,
            type_=type_,
            card_acceptor=card_acceptor,
            screening_score=screening_score,
            sender_data=sender_data,
            transaction_purpose=transaction_purpose,
            webhook=webhook,
        )

        orignalcredit_request_model.additional_properties = d
        return orignalcredit_request_model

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
