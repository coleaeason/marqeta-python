from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.expiration_offset import ExpirationOffset
    from ..models.fulfillment_response import FulfillmentResponse
    from ..models.user_association import UserAssociation


T = TypeVar("T", bound="BulkIssuanceResponse")


@_attrs_define
class BulkIssuanceResponse:
    """
    Attributes:
        card_allocation (int):
        card_product_token (str):
        fulfillment (FulfillmentResponse):
        token (str):
        card_fulfillment_time (datetime.datetime | Unset):
        cards_processed (int | Unset):
        created_time (datetime.datetime | Unset):
        expedite (bool | Unset):  Default: False.
        expiration_offset (ExpirationOffset | Unset):
        name_line1_end_index (int | Unset):
        name_line1_start_index (int | Unset):
        name_line_1_numeric_postfix (bool | Unset):  Default: False.
        name_line_1_random_postfix (bool | Unset):  Default: False.
        provider_ship_date (datetime.datetime | Unset):
        provider_shipping_method (str | Unset):
        provider_tracking_number (str | Unset):
        user_association (UserAssociation | Unset):
    """

    card_allocation: int
    card_product_token: str
    fulfillment: FulfillmentResponse
    token: str
    card_fulfillment_time: datetime.datetime | Unset = UNSET
    cards_processed: int | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    expedite: bool | Unset = False
    expiration_offset: ExpirationOffset | Unset = UNSET
    name_line1_end_index: int | Unset = UNSET
    name_line1_start_index: int | Unset = UNSET
    name_line_1_numeric_postfix: bool | Unset = False
    name_line_1_random_postfix: bool | Unset = False
    provider_ship_date: datetime.datetime | Unset = UNSET
    provider_shipping_method: str | Unset = UNSET
    provider_tracking_number: str | Unset = UNSET
    user_association: UserAssociation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_allocation = self.card_allocation

        card_product_token = self.card_product_token

        fulfillment = self.fulfillment.to_dict()

        token = self.token

        card_fulfillment_time: str | Unset = UNSET
        if not isinstance(self.card_fulfillment_time, Unset):
            card_fulfillment_time = self.card_fulfillment_time.isoformat()

        cards_processed = self.cards_processed

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        expedite = self.expedite

        expiration_offset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiration_offset, Unset):
            expiration_offset = self.expiration_offset.to_dict()

        name_line1_end_index = self.name_line1_end_index

        name_line1_start_index = self.name_line1_start_index

        name_line_1_numeric_postfix = self.name_line_1_numeric_postfix

        name_line_1_random_postfix = self.name_line_1_random_postfix

        provider_ship_date: str | Unset = UNSET
        if not isinstance(self.provider_ship_date, Unset):
            provider_ship_date = self.provider_ship_date.isoformat()

        provider_shipping_method = self.provider_shipping_method

        provider_tracking_number = self.provider_tracking_number

        user_association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user_association, Unset):
            user_association = self.user_association.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_allocation": card_allocation,
                "card_product_token": card_product_token,
                "fulfillment": fulfillment,
                "token": token,
            }
        )
        if card_fulfillment_time is not UNSET:
            field_dict["card_fulfillment_time"] = card_fulfillment_time
        if cards_processed is not UNSET:
            field_dict["cards_processed"] = cards_processed
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if expiration_offset is not UNSET:
            field_dict["expiration_offset"] = expiration_offset
        if name_line1_end_index is not UNSET:
            field_dict["name_line1_end_index"] = name_line1_end_index
        if name_line1_start_index is not UNSET:
            field_dict["name_line1_start_index"] = name_line1_start_index
        if name_line_1_numeric_postfix is not UNSET:
            field_dict["name_line_1_numeric_postfix"] = name_line_1_numeric_postfix
        if name_line_1_random_postfix is not UNSET:
            field_dict["name_line_1_random_postfix"] = name_line_1_random_postfix
        if provider_ship_date is not UNSET:
            field_dict["provider_ship_date"] = provider_ship_date
        if provider_shipping_method is not UNSET:
            field_dict["provider_shipping_method"] = provider_shipping_method
        if provider_tracking_number is not UNSET:
            field_dict["provider_tracking_number"] = provider_tracking_number
        if user_association is not UNSET:
            field_dict["user_association"] = user_association

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expiration_offset import ExpirationOffset
        from ..models.fulfillment_response import FulfillmentResponse
        from ..models.user_association import UserAssociation

        d = dict(src_dict)
        card_allocation = d.pop("card_allocation")

        card_product_token = d.pop("card_product_token")

        fulfillment = FulfillmentResponse.from_dict(d.pop("fulfillment"))

        token = d.pop("token")

        _card_fulfillment_time = d.pop("card_fulfillment_time", UNSET)
        card_fulfillment_time: datetime.datetime | Unset
        if isinstance(_card_fulfillment_time, Unset):
            card_fulfillment_time = UNSET
        else:
            card_fulfillment_time = datetime.datetime.fromisoformat(_card_fulfillment_time)

        cards_processed = d.pop("cards_processed", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        expedite = d.pop("expedite", UNSET)

        _expiration_offset = d.pop("expiration_offset", UNSET)
        expiration_offset: ExpirationOffset | Unset
        if isinstance(_expiration_offset, Unset):
            expiration_offset = UNSET
        else:
            expiration_offset = ExpirationOffset.from_dict(_expiration_offset)

        name_line1_end_index = d.pop("name_line1_end_index", UNSET)

        name_line1_start_index = d.pop("name_line1_start_index", UNSET)

        name_line_1_numeric_postfix = d.pop("name_line_1_numeric_postfix", UNSET)

        name_line_1_random_postfix = d.pop("name_line_1_random_postfix", UNSET)

        _provider_ship_date = d.pop("provider_ship_date", UNSET)
        provider_ship_date: datetime.datetime | Unset
        if isinstance(_provider_ship_date, Unset):
            provider_ship_date = UNSET
        else:
            provider_ship_date = datetime.datetime.fromisoformat(_provider_ship_date)

        provider_shipping_method = d.pop("provider_shipping_method", UNSET)

        provider_tracking_number = d.pop("provider_tracking_number", UNSET)

        _user_association = d.pop("user_association", UNSET)
        user_association: UserAssociation | Unset
        if isinstance(_user_association, Unset):
            user_association = UNSET
        else:
            user_association = UserAssociation.from_dict(_user_association)

        bulk_issuance_response = cls(
            card_allocation=card_allocation,
            card_product_token=card_product_token,
            fulfillment=fulfillment,
            token=token,
            card_fulfillment_time=card_fulfillment_time,
            cards_processed=cards_processed,
            created_time=created_time,
            expedite=expedite,
            expiration_offset=expiration_offset,
            name_line1_end_index=name_line1_end_index,
            name_line1_start_index=name_line1_start_index,
            name_line_1_numeric_postfix=name_line_1_numeric_postfix,
            name_line_1_random_postfix=name_line_1_random_postfix,
            provider_ship_date=provider_ship_date,
            provider_shipping_method=provider_shipping_method,
            provider_tracking_number=provider_tracking_number,
            user_association=user_association,
        )

        bulk_issuance_response.additional_properties = d
        return bulk_issuance_response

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
