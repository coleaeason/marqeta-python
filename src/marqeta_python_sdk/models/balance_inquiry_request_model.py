from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.balance_inquiry_request_model_account_type import BalanceInquiryRequestModelAccountType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_acceptor_model import CardAcceptorModel
    from ..models.network_fee_model import NetworkFeeModel
    from ..models.vcn_data_model import VcnDataModel
    from ..models.webhook import Webhook


T = TypeVar("T", bound="BalanceInquiryRequestModel")


@_attrs_define
class BalanceInquiryRequestModel:
    """
    Attributes:
        account_type (BalanceInquiryRequestModelAccountType):
        card_acceptor (CardAcceptorModel):
        card_token (str):
        mid (str):
        network_fees (list[NetworkFeeModel] | Unset):
        pin (str | Unset):
        vcn_data (VcnDataModel | Unset):
        webhook (Webhook | Unset):
    """

    account_type: BalanceInquiryRequestModelAccountType
    card_acceptor: CardAcceptorModel
    card_token: str
    mid: str
    network_fees: list[NetworkFeeModel] | Unset = UNSET
    pin: str | Unset = UNSET
    vcn_data: VcnDataModel | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_type = self.account_type.value

        card_acceptor = self.card_acceptor.to_dict()

        card_token = self.card_token

        mid = self.mid

        network_fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network_fees, Unset):
            network_fees = []
            for network_fees_item_data in self.network_fees:
                network_fees_item = network_fees_item_data.to_dict()
                network_fees.append(network_fees_item)

        pin = self.pin

        vcn_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vcn_data, Unset):
            vcn_data = self.vcn_data.to_dict()

        webhook: dict[str, Any] | Unset = UNSET
        if not isinstance(self.webhook, Unset):
            webhook = self.webhook.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_type": account_type,
                "card_acceptor": card_acceptor,
                "card_token": card_token,
                "mid": mid,
            }
        )
        if network_fees is not UNSET:
            field_dict["network_fees"] = network_fees
        if pin is not UNSET:
            field_dict["pin"] = pin
        if vcn_data is not UNSET:
            field_dict["vcn_data"] = vcn_data
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_acceptor_model import CardAcceptorModel
        from ..models.network_fee_model import NetworkFeeModel
        from ..models.vcn_data_model import VcnDataModel
        from ..models.webhook import Webhook

        d = dict(src_dict)
        account_type = BalanceInquiryRequestModelAccountType(d.pop("account_type"))

        card_acceptor = CardAcceptorModel.from_dict(d.pop("card_acceptor"))

        card_token = d.pop("card_token")

        mid = d.pop("mid")

        _network_fees = d.pop("network_fees", UNSET)
        network_fees: list[NetworkFeeModel] | Unset = UNSET
        if _network_fees is not UNSET:
            network_fees = []
            for network_fees_item_data in _network_fees:
                network_fees_item = NetworkFeeModel.from_dict(network_fees_item_data)

                network_fees.append(network_fees_item)

        pin = d.pop("pin", UNSET)

        _vcn_data = d.pop("vcn_data", UNSET)
        vcn_data: VcnDataModel | Unset
        if isinstance(_vcn_data, Unset):
            vcn_data = UNSET
        else:
            vcn_data = VcnDataModel.from_dict(_vcn_data)

        _webhook = d.pop("webhook", UNSET)
        webhook: Webhook | Unset
        if isinstance(_webhook, Unset):
            webhook = UNSET
        else:
            webhook = Webhook.from_dict(_webhook)

        balance_inquiry_request_model = cls(
            account_type=account_type,
            card_acceptor=card_acceptor,
            card_token=card_token,
            mid=mid,
            network_fees=network_fees,
            pin=pin,
            vcn_data=vcn_data,
            webhook=webhook,
        )

        balance_inquiry_request_model.additional_properties = d
        return balance_inquiry_request_model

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
