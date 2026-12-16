from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_acceptor_model import CardAcceptorModel
    from ..models.card_options import CardOptions
    from ..models.network_fee_model import NetworkFeeModel
    from ..models.network_metadata import NetworkMetadata
    from ..models.transaction_options import TransactionOptions
    from ..models.vcn_data_model import VcnDataModel
    from ..models.webhook import Webhook


T = TypeVar("T", bound="AuthRequestModel")


@_attrs_define
class AuthRequestModel:
    """
    Attributes:
        amount (float):
        card_token (str):
        mid (str):
        card_acceptor (CardAcceptorModel | Unset):
        card_options (CardOptions | Unset):
        cash_back_amount (float | Unset):
        is_pre_auth (bool | Unset):  Default: False.
        network_fees (list[NetworkFeeModel] | Unset):
        network_metadata (NetworkMetadata | Unset): Contains network-related metadata for the transaction, including
            details about the card program and the card product.
            Returned if provided by the card network
        pin (str | Unset):
        transaction_options (TransactionOptions | Unset):
        vcn_data (VcnDataModel | Unset):
        webhook (Webhook | Unset):
    """

    amount: float
    card_token: str
    mid: str
    card_acceptor: CardAcceptorModel | Unset = UNSET
    card_options: CardOptions | Unset = UNSET
    cash_back_amount: float | Unset = UNSET
    is_pre_auth: bool | Unset = False
    network_fees: list[NetworkFeeModel] | Unset = UNSET
    network_metadata: NetworkMetadata | Unset = UNSET
    pin: str | Unset = UNSET
    transaction_options: TransactionOptions | Unset = UNSET
    vcn_data: VcnDataModel | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        card_token = self.card_token

        mid = self.mid

        card_acceptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_acceptor, Unset):
            card_acceptor = self.card_acceptor.to_dict()

        card_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_options, Unset):
            card_options = self.card_options.to_dict()

        cash_back_amount = self.cash_back_amount

        is_pre_auth = self.is_pre_auth

        network_fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network_fees, Unset):
            network_fees = []
            for network_fees_item_data in self.network_fees:
                network_fees_item = network_fees_item_data.to_dict()
                network_fees.append(network_fees_item)

        network_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_metadata, Unset):
            network_metadata = self.network_metadata.to_dict()

        pin = self.pin

        transaction_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_options, Unset):
            transaction_options = self.transaction_options.to_dict()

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
                "amount": amount,
                "card_token": card_token,
                "mid": mid,
            }
        )
        if card_acceptor is not UNSET:
            field_dict["card_acceptor"] = card_acceptor
        if card_options is not UNSET:
            field_dict["card_options"] = card_options
        if cash_back_amount is not UNSET:
            field_dict["cash_back_amount"] = cash_back_amount
        if is_pre_auth is not UNSET:
            field_dict["is_pre_auth"] = is_pre_auth
        if network_fees is not UNSET:
            field_dict["network_fees"] = network_fees
        if network_metadata is not UNSET:
            field_dict["network_metadata"] = network_metadata
        if pin is not UNSET:
            field_dict["pin"] = pin
        if transaction_options is not UNSET:
            field_dict["transaction_options"] = transaction_options
        if vcn_data is not UNSET:
            field_dict["vcn_data"] = vcn_data
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_acceptor_model import CardAcceptorModel
        from ..models.card_options import CardOptions
        from ..models.network_fee_model import NetworkFeeModel
        from ..models.network_metadata import NetworkMetadata
        from ..models.transaction_options import TransactionOptions
        from ..models.vcn_data_model import VcnDataModel
        from ..models.webhook import Webhook

        d = dict(src_dict)
        amount = d.pop("amount")

        card_token = d.pop("card_token")

        mid = d.pop("mid")

        _card_acceptor = d.pop("card_acceptor", UNSET)
        card_acceptor: CardAcceptorModel | Unset
        if isinstance(_card_acceptor, Unset):
            card_acceptor = UNSET
        else:
            card_acceptor = CardAcceptorModel.from_dict(_card_acceptor)

        _card_options = d.pop("card_options", UNSET)
        card_options: CardOptions | Unset
        if isinstance(_card_options, Unset):
            card_options = UNSET
        else:
            card_options = CardOptions.from_dict(_card_options)

        cash_back_amount = d.pop("cash_back_amount", UNSET)

        is_pre_auth = d.pop("is_pre_auth", UNSET)

        _network_fees = d.pop("network_fees", UNSET)
        network_fees: list[NetworkFeeModel] | Unset = UNSET
        if _network_fees is not UNSET:
            network_fees = []
            for network_fees_item_data in _network_fees:
                network_fees_item = NetworkFeeModel.from_dict(network_fees_item_data)

                network_fees.append(network_fees_item)

        _network_metadata = d.pop("network_metadata", UNSET)
        network_metadata: NetworkMetadata | Unset
        if isinstance(_network_metadata, Unset):
            network_metadata = UNSET
        else:
            network_metadata = NetworkMetadata.from_dict(_network_metadata)

        pin = d.pop("pin", UNSET)

        _transaction_options = d.pop("transaction_options", UNSET)
        transaction_options: TransactionOptions | Unset
        if isinstance(_transaction_options, Unset):
            transaction_options = UNSET
        else:
            transaction_options = TransactionOptions.from_dict(_transaction_options)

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

        auth_request_model = cls(
            amount=amount,
            card_token=card_token,
            mid=mid,
            card_acceptor=card_acceptor,
            card_options=card_options,
            cash_back_amount=cash_back_amount,
            is_pre_auth=is_pre_auth,
            network_fees=network_fees,
            network_metadata=network_metadata,
            pin=pin,
            transaction_options=transaction_options,
            vcn_data=vcn_data,
            webhook=webhook,
        )

        auth_request_model.additional_properties = d
        return auth_request_model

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
