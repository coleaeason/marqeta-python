from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.digital_wallet_token_transition_request_channel import DigitalWalletTokenTransitionRequestChannel
from ..models.digital_wallet_token_transition_request_reason_code import DigitalWalletTokenTransitionRequestReasonCode
from ..models.digital_wallet_token_transition_request_state import DigitalWalletTokenTransitionRequestState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.digital_wallet_token_hash import DigitalWalletTokenHash


T = TypeVar("T", bound="DigitalWalletTokenTransitionRequest")


@_attrs_define
class DigitalWalletTokenTransitionRequest:
    """
    Attributes:
        digital_wallet_token (DigitalWalletTokenHash): Contains identifiers of the digital wallet token resource and the
            card resource.
        state (DigitalWalletTokenTransitionRequestState): Specifies the state to which the digital wallet token will
            transition.

            The original state is `REQUESTED`. You cannot modify the state if its current value is either `REQUEST_DECLINED`
            or `TERMINATED`.
        channel (DigitalWalletTokenTransitionRequestChannel | Unset): Mechanism by which the transition was initiated.
        reason (str | Unset): The reason for the transition.
        reason_code (DigitalWalletTokenTransitionRequestReasonCode | Unset): Standard code describing the reason for the
            transition.

            *NOTE:* This field is required if your program uses v2 of the `user_card_state_version`, which is a program-
            specific configuration value that is managed by Marqeta and cannot be accessed via the API.
            To learn more about the `user_card_state_version` program configuration, contact your Marqeta representative.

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
        token (str | Unset): The unique identifier of the digital wallet token transition (not the identifier of the
            digital wallet token itself).

            If you do not include a value for the `token` field, the system will generate one automatically.
            This value is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
        token_reference_id (str | Unset): The unique identifier of the digital wallet token within the card network.
            The `token_reference_id` is unique at the card network level.
    """

    digital_wallet_token: DigitalWalletTokenHash
    state: DigitalWalletTokenTransitionRequestState
    channel: DigitalWalletTokenTransitionRequestChannel | Unset = UNSET
    reason: str | Unset = UNSET
    reason_code: DigitalWalletTokenTransitionRequestReasonCode | Unset = UNSET
    token: str | Unset = UNSET
    token_reference_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        digital_wallet_token = self.digital_wallet_token.to_dict()

        state = self.state.value

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value

        reason = self.reason

        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.value

        token = self.token

        token_reference_id = self.token_reference_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "digital_wallet_token": digital_wallet_token,
                "state": state,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if token is not UNSET:
            field_dict["token"] = token
        if token_reference_id is not UNSET:
            field_dict["token_reference_id"] = token_reference_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.digital_wallet_token_hash import DigitalWalletTokenHash

        d = dict(src_dict)
        digital_wallet_token = DigitalWalletTokenHash.from_dict(d.pop("digital_wallet_token"))

        state = DigitalWalletTokenTransitionRequestState(d.pop("state"))

        _channel = d.pop("channel", UNSET)
        channel: DigitalWalletTokenTransitionRequestChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = DigitalWalletTokenTransitionRequestChannel(_channel)

        reason = d.pop("reason", UNSET)

        _reason_code = d.pop("reason_code", UNSET)
        reason_code: DigitalWalletTokenTransitionRequestReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = DigitalWalletTokenTransitionRequestReasonCode(_reason_code)

        token = d.pop("token", UNSET)

        token_reference_id = d.pop("token_reference_id", UNSET)

        digital_wallet_token_transition_request = cls(
            digital_wallet_token=digital_wallet_token,
            state=state,
            channel=channel,
            reason=reason,
            reason_code=reason_code,
            token=token,
            token_reference_id=token_reference_id,
        )

        digital_wallet_token_transition_request.additional_properties = d
        return digital_wallet_token_transition_request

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
