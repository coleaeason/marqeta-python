from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transaction_metadata_memo import TransactionMetadataMemo
from ..models.transaction_metadata_moto_indicator import TransactionMetadataMotoIndicator
from ..models.transaction_metadata_payment_channel import TransactionMetadataPaymentChannel
from ..models.transaction_metadata_transaction_category import TransactionMetadataTransactionCategory
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.airline import Airline
    from ..models.transit import Transit


T = TypeVar("T", bound="TransactionMetadata")


@_attrs_define
class TransactionMetadata:
    """Contains merchant-provided metadata related to the transaction, including details about lodging- and transit-related
    purchases.

    May be returned if the request uses Transaction Model v2 of the Marqeta Core API.
    Not returned for Transaction Model v1 requests.

        Attributes:
            airline (Airline | Unset): Contains information about airline-related transactions.
            authorization_life_cycle (int | Unset): Number of days the pre-authorization is in effect.
            cross_border_transaction (bool | Unset): Whether the transaction is cross-border, i.e., when the merchant and
                the cardholder are located in two different countries. Default: False.
            is_deferred_authorization (bool | Unset): Indicates an offline authorization made during an interruption of card
                network connectivity, such as a purchase on a flight.
            is_lodging_auto_rental (bool | Unset): Whether the transaction is a lodging or vehicle rental. Default: False.
            lodging_auto_rental_start_date (datetime.datetime | Unset): Date and time when the lodging check-in or vehicle
                rental began.
            memo (TransactionMetadataMemo | Unset): Indicates a credit or debit adjustment in a clearing transaction.
            moto_indicator (TransactionMetadataMotoIndicator | Unset): Indicates the type of mail or telephone order
                transaction.
            one_leg_out (bool | Unset):
            payment_channel (TransactionMetadataPaymentChannel | Unset): Channel from which the transaction was originated.
            special_purchase_id (str | Unset):
            transaction_category (TransactionMetadataTransactionCategory | Unset): Type of product or service being
                purchased, if provided by the merchant.
            transit (Transit | Unset): Contains merchant-provided, transit-related metadata related to the transaction.
    """

    airline: Airline | Unset = UNSET
    authorization_life_cycle: int | Unset = UNSET
    cross_border_transaction: bool | Unset = False
    is_deferred_authorization: bool | Unset = UNSET
    is_lodging_auto_rental: bool | Unset = False
    lodging_auto_rental_start_date: datetime.datetime | Unset = UNSET
    memo: TransactionMetadataMemo | Unset = UNSET
    moto_indicator: TransactionMetadataMotoIndicator | Unset = UNSET
    one_leg_out: bool | Unset = UNSET
    payment_channel: TransactionMetadataPaymentChannel | Unset = UNSET
    special_purchase_id: str | Unset = UNSET
    transaction_category: TransactionMetadataTransactionCategory | Unset = UNSET
    transit: Transit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        airline: dict[str, Any] | Unset = UNSET
        if not isinstance(self.airline, Unset):
            airline = self.airline.to_dict()

        authorization_life_cycle = self.authorization_life_cycle

        cross_border_transaction = self.cross_border_transaction

        is_deferred_authorization = self.is_deferred_authorization

        is_lodging_auto_rental = self.is_lodging_auto_rental

        lodging_auto_rental_start_date: str | Unset = UNSET
        if not isinstance(self.lodging_auto_rental_start_date, Unset):
            lodging_auto_rental_start_date = self.lodging_auto_rental_start_date.isoformat()

        memo: str | Unset = UNSET
        if not isinstance(self.memo, Unset):
            memo = self.memo.value

        moto_indicator: str | Unset = UNSET
        if not isinstance(self.moto_indicator, Unset):
            moto_indicator = self.moto_indicator.value

        one_leg_out = self.one_leg_out

        payment_channel: str | Unset = UNSET
        if not isinstance(self.payment_channel, Unset):
            payment_channel = self.payment_channel.value

        special_purchase_id = self.special_purchase_id

        transaction_category: str | Unset = UNSET
        if not isinstance(self.transaction_category, Unset):
            transaction_category = self.transaction_category.value

        transit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transit, Unset):
            transit = self.transit.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if airline is not UNSET:
            field_dict["airline"] = airline
        if authorization_life_cycle is not UNSET:
            field_dict["authorization_life_cycle"] = authorization_life_cycle
        if cross_border_transaction is not UNSET:
            field_dict["cross_border_transaction"] = cross_border_transaction
        if is_deferred_authorization is not UNSET:
            field_dict["is_deferred_authorization"] = is_deferred_authorization
        if is_lodging_auto_rental is not UNSET:
            field_dict["is_lodging_auto_rental"] = is_lodging_auto_rental
        if lodging_auto_rental_start_date is not UNSET:
            field_dict["lodging_auto_rental_start_date"] = lodging_auto_rental_start_date
        if memo is not UNSET:
            field_dict["memo"] = memo
        if moto_indicator is not UNSET:
            field_dict["moto_indicator"] = moto_indicator
        if one_leg_out is not UNSET:
            field_dict["one_leg_out"] = one_leg_out
        if payment_channel is not UNSET:
            field_dict["payment_channel"] = payment_channel
        if special_purchase_id is not UNSET:
            field_dict["special_purchase_id"] = special_purchase_id
        if transaction_category is not UNSET:
            field_dict["transaction_category"] = transaction_category
        if transit is not UNSET:
            field_dict["transit"] = transit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airline import Airline
        from ..models.transit import Transit

        d = dict(src_dict)
        _airline = d.pop("airline", UNSET)
        airline: Airline | Unset
        if isinstance(_airline, Unset):
            airline = UNSET
        else:
            airline = Airline.from_dict(_airline)

        authorization_life_cycle = d.pop("authorization_life_cycle", UNSET)

        cross_border_transaction = d.pop("cross_border_transaction", UNSET)

        is_deferred_authorization = d.pop("is_deferred_authorization", UNSET)

        is_lodging_auto_rental = d.pop("is_lodging_auto_rental", UNSET)

        _lodging_auto_rental_start_date = d.pop("lodging_auto_rental_start_date", UNSET)
        lodging_auto_rental_start_date: datetime.datetime | Unset
        if isinstance(_lodging_auto_rental_start_date, Unset):
            lodging_auto_rental_start_date = UNSET
        else:
            lodging_auto_rental_start_date = datetime.datetime.fromisoformat(_lodging_auto_rental_start_date)

        _memo = d.pop("memo", UNSET)
        memo: TransactionMetadataMemo | Unset
        if isinstance(_memo, Unset):
            memo = UNSET
        else:
            memo = TransactionMetadataMemo(_memo)

        _moto_indicator = d.pop("moto_indicator", UNSET)
        moto_indicator: TransactionMetadataMotoIndicator | Unset
        if isinstance(_moto_indicator, Unset):
            moto_indicator = UNSET
        else:
            moto_indicator = TransactionMetadataMotoIndicator(_moto_indicator)

        one_leg_out = d.pop("one_leg_out", UNSET)

        _payment_channel = d.pop("payment_channel", UNSET)
        payment_channel: TransactionMetadataPaymentChannel | Unset
        if isinstance(_payment_channel, Unset):
            payment_channel = UNSET
        else:
            payment_channel = TransactionMetadataPaymentChannel(_payment_channel)

        special_purchase_id = d.pop("special_purchase_id", UNSET)

        _transaction_category = d.pop("transaction_category", UNSET)
        transaction_category: TransactionMetadataTransactionCategory | Unset
        if isinstance(_transaction_category, Unset):
            transaction_category = UNSET
        else:
            transaction_category = TransactionMetadataTransactionCategory(_transaction_category)

        _transit = d.pop("transit", UNSET)
        transit: Transit | Unset
        if isinstance(_transit, Unset):
            transit = UNSET
        else:
            transit = Transit.from_dict(_transit)

        transaction_metadata = cls(
            airline=airline,
            authorization_life_cycle=authorization_life_cycle,
            cross_border_transaction=cross_border_transaction,
            is_deferred_authorization=is_deferred_authorization,
            is_lodging_auto_rental=is_lodging_auto_rental,
            lodging_auto_rental_start_date=lodging_auto_rental_start_date,
            memo=memo,
            moto_indicator=moto_indicator,
            one_leg_out=one_leg_out,
            payment_channel=payment_channel,
            special_purchase_id=special_purchase_id,
            transaction_category=transaction_category,
            transit=transit,
        )

        transaction_metadata.additional_properties = d
        return transaction_metadata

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
