from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_fee_model import NetworkFeeModel
    from ..models.transaction_options import TransactionOptions
    from ..models.vcn_data_model import VcnDataModel
    from ..models.webhook import Webhook


T = TypeVar("T", bound="AuthorizationAdviceModel")


@_attrs_define
class AuthorizationAdviceModel:
    """
    Attributes:
        amount (float):
        original_transaction_token (str):
        network_fees (list[NetworkFeeModel] | Unset):
        transaction_options (TransactionOptions | Unset):
        vcn_data (VcnDataModel | Unset):
        webhook (Webhook | Unset):
    """

    amount: float
    original_transaction_token: str
    network_fees: list[NetworkFeeModel] | Unset = UNSET
    transaction_options: TransactionOptions | Unset = UNSET
    vcn_data: VcnDataModel | Unset = UNSET
    webhook: Webhook | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        original_transaction_token = self.original_transaction_token

        network_fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network_fees, Unset):
            network_fees = []
            for network_fees_item_data in self.network_fees:
                network_fees_item = network_fees_item_data.to_dict()
                network_fees.append(network_fees_item)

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
                "original_transaction_token": original_transaction_token,
            }
        )
        if network_fees is not UNSET:
            field_dict["network_fees"] = network_fees
        if transaction_options is not UNSET:
            field_dict["transaction_options"] = transaction_options
        if vcn_data is not UNSET:
            field_dict["vcn_data"] = vcn_data
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_fee_model import NetworkFeeModel
        from ..models.transaction_options import TransactionOptions
        from ..models.vcn_data_model import VcnDataModel
        from ..models.webhook import Webhook

        d = dict(src_dict)
        amount = d.pop("amount")

        original_transaction_token = d.pop("original_transaction_token")

        _network_fees = d.pop("network_fees", UNSET)
        network_fees: list[NetworkFeeModel] | Unset = UNSET
        if _network_fees is not UNSET:
            network_fees = []
            for network_fees_item_data in _network_fees:
                network_fees_item = NetworkFeeModel.from_dict(network_fees_item_data)

                network_fees.append(network_fees_item)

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

        authorization_advice_model = cls(
            amount=amount,
            original_transaction_token=original_transaction_token,
            network_fees=network_fees,
            transaction_options=transaction_options,
            vcn_data=vcn_data,
            webhook=webhook,
        )

        authorization_advice_model.additional_properties = d
        return authorization_advice_model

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
