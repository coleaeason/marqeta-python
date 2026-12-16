from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_transition_response_channel import CardTransitionResponseChannel
from ..models.card_transition_response_fulfillment_status import CardTransitionResponseFulfillmentStatus
from ..models.card_transition_response_reason_code import CardTransitionResponseReasonCode
from ..models.card_transition_response_state import CardTransitionResponseState
from ..models.card_transition_response_type import CardTransitionResponseType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_fulfillment_request import CardFulfillmentRequest
    from ..models.card_metadata import CardMetadata
    from ..models.cardholder_metadata import CardholderMetadata
    from ..models.validations_response import ValidationsResponse


T = TypeVar("T", bound="CardTransitionResponse")


@_attrs_define
class CardTransitionResponse:
    """
    Attributes:
        barcode (str):
        card_product_token (str):
        card_token (str):
        channel (CardTransitionResponseChannel):
        expiration (str):
        expiration_time (str):
        fulfillment_status (CardTransitionResponseFulfillmentStatus):
        last_four (str):
        pan (str):
        pin_is_set (bool):  Default: False.
        state (CardTransitionResponseState):
        token (str):
        type_ (CardTransitionResponseType):
        user_token (str):
        bulk_issuance_token (str | Unset):
        card (CardMetadata | Unset):
        created_time (datetime.datetime | Unset):
        created_timestamp (datetime.datetime | Unset):
        expedite (bool | Unset):  Default: False.
        fulfillment (CardFulfillmentRequest | Unset):
        new_pan_from_card_token (str | Unset):
        reason (str | Unset):
        reason_code (CardTransitionResponseReasonCode | Unset):
        reissue_pan_from_card_token (str | Unset):
        user (CardholderMetadata | Unset): Contains customer-provided information about the cardholder that performed
            the transaction.
        validations (ValidationsResponse | Unset):
    """

    barcode: str
    card_product_token: str
    card_token: str
    channel: CardTransitionResponseChannel
    expiration: str
    expiration_time: str
    fulfillment_status: CardTransitionResponseFulfillmentStatus
    last_four: str
    pan: str
    state: CardTransitionResponseState
    token: str
    type_: CardTransitionResponseType
    user_token: str
    pin_is_set: bool = False
    bulk_issuance_token: str | Unset = UNSET
    card: CardMetadata | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    expedite: bool | Unset = False
    fulfillment: CardFulfillmentRequest | Unset = UNSET
    new_pan_from_card_token: str | Unset = UNSET
    reason: str | Unset = UNSET
    reason_code: CardTransitionResponseReasonCode | Unset = UNSET
    reissue_pan_from_card_token: str | Unset = UNSET
    user: CardholderMetadata | Unset = UNSET
    validations: ValidationsResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        barcode = self.barcode

        card_product_token = self.card_product_token

        card_token = self.card_token

        channel = self.channel.value

        expiration = self.expiration

        expiration_time = self.expiration_time

        fulfillment_status = self.fulfillment_status.value

        last_four = self.last_four

        pan = self.pan

        pin_is_set = self.pin_is_set

        state = self.state.value

        token = self.token

        type_ = self.type_.value

        user_token = self.user_token

        bulk_issuance_token = self.bulk_issuance_token

        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        expedite = self.expedite

        fulfillment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fulfillment, Unset):
            fulfillment = self.fulfillment.to_dict()

        new_pan_from_card_token = self.new_pan_from_card_token

        reason = self.reason

        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        reissue_pan_from_card_token = self.reissue_pan_from_card_token

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        validations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.validations, Unset):
            validations = self.validations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "barcode": barcode,
                "card_product_token": card_product_token,
                "card_token": card_token,
                "channel": channel,
                "expiration": expiration,
                "expiration_time": expiration_time,
                "fulfillment_status": fulfillment_status,
                "last_four": last_four,
                "pan": pan,
                "pin_is_set": pin_is_set,
                "state": state,
                "token": token,
                "type": type_,
                "user_token": user_token,
            }
        )
        if bulk_issuance_token is not UNSET:
            field_dict["bulk_issuance_token"] = bulk_issuance_token
        if card is not UNSET:
            field_dict["card"] = card
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if created_timestamp is not UNSET:
            field_dict["created_timestamp"] = created_timestamp
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if fulfillment is not UNSET:
            field_dict["fulfillment"] = fulfillment
        if new_pan_from_card_token is not UNSET:
            field_dict["new_pan_from_card_token"] = new_pan_from_card_token
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if reissue_pan_from_card_token is not UNSET:
            field_dict["reissue_pan_from_card_token"] = reissue_pan_from_card_token
        if user is not UNSET:
            field_dict["user"] = user
        if validations is not UNSET:
            field_dict["validations"] = validations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_fulfillment_request import CardFulfillmentRequest
        from ..models.card_metadata import CardMetadata
        from ..models.cardholder_metadata import CardholderMetadata
        from ..models.validations_response import ValidationsResponse

        d = dict(src_dict)
        barcode = d.pop("barcode")

        card_product_token = d.pop("card_product_token")

        card_token = d.pop("card_token")

        channel = CardTransitionResponseChannel(d.pop("channel"))

        expiration = d.pop("expiration")

        expiration_time = d.pop("expiration_time")

        fulfillment_status = CardTransitionResponseFulfillmentStatus(d.pop("fulfillment_status"))

        last_four = d.pop("last_four")

        pan = d.pop("pan")

        pin_is_set = d.pop("pin_is_set")

        state = CardTransitionResponseState(d.pop("state"))

        token = d.pop("token")

        type_ = CardTransitionResponseType(d.pop("type"))

        user_token = d.pop("user_token")

        bulk_issuance_token = d.pop("bulk_issuance_token", UNSET)

        _card = d.pop("card", UNSET)
        card: CardMetadata | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = CardMetadata.from_dict(_card)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _created_timestamp = d.pop("created_timestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset):
            created_timestamp = UNSET
        else:
            created_timestamp = datetime.datetime.fromisoformat(_created_timestamp)

        expedite = d.pop("expedite", UNSET)

        _fulfillment = d.pop("fulfillment", UNSET)
        fulfillment: CardFulfillmentRequest | Unset
        if isinstance(_fulfillment, Unset):
            fulfillment = UNSET
        else:
            fulfillment = CardFulfillmentRequest.from_dict(_fulfillment)

        new_pan_from_card_token = d.pop("new_pan_from_card_token", UNSET)

        reason = d.pop("reason", UNSET)

        _reason_code = d.pop("reason_code", UNSET)
        reason_code: CardTransitionResponseReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = CardTransitionResponseReasonCode(_reason_code)

        reissue_pan_from_card_token = d.pop("reissue_pan_from_card_token", UNSET)

        _user = d.pop("user", UNSET)
        user: CardholderMetadata | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = CardholderMetadata.from_dict(_user)

        _validations = d.pop("validations", UNSET)
        validations: ValidationsResponse | Unset
        if isinstance(_validations, Unset):
            validations = UNSET
        else:
            validations = ValidationsResponse.from_dict(_validations)

        card_transition_response = cls(
            barcode=barcode,
            card_product_token=card_product_token,
            card_token=card_token,
            channel=channel,
            expiration=expiration,
            expiration_time=expiration_time,
            fulfillment_status=fulfillment_status,
            last_four=last_four,
            pan=pan,
            pin_is_set=pin_is_set,
            state=state,
            token=token,
            type_=type_,
            user_token=user_token,
            bulk_issuance_token=bulk_issuance_token,
            card=card,
            created_time=created_time,
            created_timestamp=created_timestamp,
            expedite=expedite,
            fulfillment=fulfillment,
            new_pan_from_card_token=new_pan_from_card_token,
            reason=reason,
            reason_code=reason_code,
            reissue_pan_from_card_token=reissue_pan_from_card_token,
            user=user,
            validations=validations,
        )

        card_transition_response.additional_properties = d
        return card_transition_response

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
