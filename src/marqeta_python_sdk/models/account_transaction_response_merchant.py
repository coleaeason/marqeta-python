from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_transaction_response_merchant_address import AccountTransactionResponseMerchantAddress


T = TypeVar("T", bound="AccountTransactionResponseMerchant")


@_attrs_define
class AccountTransactionResponseMerchant:
    """Merchant information for the transaction.

    Attributes:
        address (AccountTransactionResponseMerchantAddress | Unset): Merchant address information.
        mcc (None | str | Unset): Merchant category code.
        name (str | Unset): Name of the merchant.
    """

    address: AccountTransactionResponseMerchantAddress | Unset = UNSET
    mcc: None | str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        mcc: None | str | Unset
        if isinstance(self.mcc, Unset):
            mcc = UNSET
        else:
            mcc = self.mcc

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address is not UNSET:
            field_dict["address"] = address
        if mcc is not UNSET:
            field_dict["mcc"] = mcc
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_transaction_response_merchant_address import AccountTransactionResponseMerchantAddress

        d = dict(src_dict)
        _address = d.pop("address", UNSET)
        address: AccountTransactionResponseMerchantAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = AccountTransactionResponseMerchantAddress.from_dict(_address)

        def _parse_mcc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mcc = _parse_mcc(d.pop("mcc", UNSET))

        name = d.pop("name", UNSET)

        account_transaction_response_merchant = cls(
            address=address,
            mcc=mcc,
            name=name,
        )

        account_transaction_response_merchant.additional_properties = d
        return account_transaction_response_merchant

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
