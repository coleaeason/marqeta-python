from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.digital_wallet_token_transition_response_channel import DigitalWalletTokenTransitionResponseChannel
from ..models.digital_wallet_token_transition_response_fulfillment_status import (
    DigitalWalletTokenTransitionResponseFulfillmentStatus,
)
from ..models.digital_wallet_token_transition_response_reason_code import DigitalWalletTokenTransitionResponseReasonCode
from ..models.digital_wallet_token_transition_response_state import DigitalWalletTokenTransitionResponseState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_swap_hash import CardSwapHash
    from ..models.digital_wallet_token_hash import DigitalWalletTokenHash


T = TypeVar("T", bound="DigitalWalletTokenTransitionResponse")


@_attrs_define
class DigitalWalletTokenTransitionResponse:
    """
    Attributes:
        channel (DigitalWalletTokenTransitionResponseChannel): Mechanism by which the transition was initiated.
        digital_wallet_token (DigitalWalletTokenHash): Contains identifiers of the digital wallet token resource and the
            card resource.
        fulfillment_status (DigitalWalletTokenTransitionResponseFulfillmentStatus): Provisioning status of the digital
            wallet token.
        state (DigitalWalletTokenTransitionResponseState): Specifies the state to which the digital wallet token is
            transitioning.
        token (str): Unique identifier of the digital wallet token transition, and not the identifier of the digital
            wallet token itself.
        type_ (str): Type of digital wallet token transition.
            `state.activated`, for example.
        card_swap (CardSwapHash | Unset): Contains identifiers for swapping digital wallet tokens between cards.
        created_time (datetime.datetime | Unset): Date and time when the transition was created, in UTC.
        reason (str | Unset): Reason for the transition.
        reason_code (DigitalWalletTokenTransitionResponseReasonCode | Unset): Standard code describing the reason for
            the transition:

            * *00:* Object activated for the first time
            * *01:* Requested by you
            * *02:* Inactivity over time
            * *03:* This address cannot accept mail or the addressee is unknown
            * *04:* Negative account balance
            * *05:* Account under review
            * *06:* Suspicious activity was identified
            * *07:* Activity outside the program parameters was identified
            * *08:* Confirmed fraud was identified
            * *09:* Matched with an Office of Foreign Assets Control list
            * *10:* Card was reported lost
            * *11:* Card information was cloned
            * *12:* Account or card information was compromised
            * *13:* Temporary status change while on hold/leave
            * *14:* Initiated by Marqeta
            * *15:* Initiated by issuer
            * *16:* Card expired
            * *17:* Failed KYC
            * *18:* Changed to `ACTIVE` because information was properly validated
            * *19:* Changed to `ACTIVE` because account activity was properly validated
            * *20:* Change occurred prior to the normalization of reason codes
            * *21:* Initiated by a third party, often a digital wallet provider
            * *22:* PIN retry limit reached
            * *23:* Card was reported stolen
            * *24:* Address issue
            * *25:* Name issue
            * *26:* SSN issue
            * *27:* DOB issue
            * *28:* Email issue
            * *29:* Phone issue
            * *30:* Account/fulfillment mismatch
            * *31:* Other reason
            * *32:* Unblock request
            * *86:* Notification of death
    """

    channel: DigitalWalletTokenTransitionResponseChannel
    digital_wallet_token: DigitalWalletTokenHash
    fulfillment_status: DigitalWalletTokenTransitionResponseFulfillmentStatus
    state: DigitalWalletTokenTransitionResponseState
    token: str
    type_: str
    card_swap: CardSwapHash | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    reason: str | Unset = UNSET
    reason_code: DigitalWalletTokenTransitionResponseReasonCode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel.value

        digital_wallet_token = self.digital_wallet_token.to_dict()

        fulfillment_status = self.fulfillment_status.value

        state = self.state.value

        token = self.token

        type_ = self.type_

        card_swap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_swap, Unset):
            card_swap = self.card_swap.to_dict()

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        reason = self.reason

        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "digital_wallet_token": digital_wallet_token,
                "fulfillment_status": fulfillment_status,
                "state": state,
                "token": token,
                "type": type_,
            }
        )
        if card_swap is not UNSET:
            field_dict["card_swap"] = card_swap
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_swap_hash import CardSwapHash
        from ..models.digital_wallet_token_hash import DigitalWalletTokenHash

        d = dict(src_dict)
        channel = DigitalWalletTokenTransitionResponseChannel(d.pop("channel"))

        digital_wallet_token = DigitalWalletTokenHash.from_dict(d.pop("digital_wallet_token"))

        fulfillment_status = DigitalWalletTokenTransitionResponseFulfillmentStatus(d.pop("fulfillment_status"))

        state = DigitalWalletTokenTransitionResponseState(d.pop("state"))

        token = d.pop("token")

        type_ = d.pop("type")

        _card_swap = d.pop("card_swap", UNSET)
        card_swap: CardSwapHash | Unset
        if isinstance(_card_swap, Unset):
            card_swap = UNSET
        else:
            card_swap = CardSwapHash.from_dict(_card_swap)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        reason = d.pop("reason", UNSET)

        _reason_code = d.pop("reason_code", UNSET)
        reason_code: DigitalWalletTokenTransitionResponseReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = DigitalWalletTokenTransitionResponseReasonCode(_reason_code)

        digital_wallet_token_transition_response = cls(
            channel=channel,
            digital_wallet_token=digital_wallet_token,
            fulfillment_status=fulfillment_status,
            state=state,
            token=token,
            type_=type_,
            card_swap=card_swap,
            created_time=created_time,
            reason=reason,
            reason_code=reason_code,
        )

        digital_wallet_token_transition_response.additional_properties = d
        return digital_wallet_token_transition_response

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
