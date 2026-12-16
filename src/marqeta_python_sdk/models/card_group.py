from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CardGroup")


@_attrs_define
class CardGroup:
    """Request body for a Card Group object

    Attributes:
        source_card_token (str): Unique identifier of the card token associated with group. This is the card that will
            be used to create the card group.
            The Card Group Service will send a request to JCard to verify that this card is not a reissue or replacement.
        token (str): Unique identifier of the card group.

            If you do not include a token, the system will generate one automatically.
            This token is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
        card_tokens (list[str] | Unset): Array of card tokens associated with group. There will be at least one card
            token in the array.
        created_time (datetime.datetime | Unset): Date and time the card group was created in the system.
            The date and time is provided in ISO 8601 format.
        last_issued_card_token (str | Unset): Unique identifier of the last reissued card token associated with group.
            It may be empty if there is no reissued card.
        updated_time (datetime.datetime | Unset): Date and time the card group was last updated in the system.
            The date and time is provided in ISO 8601 format.
        user_token (str | Unset): Unique identifier of the user this card group belongs to.
    """

    source_card_token: str
    token: str
    card_tokens: list[str] | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    last_issued_card_token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_card_token = self.source_card_token

        token = self.token

        card_tokens: list[str] | Unset = UNSET
        if not isinstance(self.card_tokens, Unset):
            card_tokens = self.card_tokens

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        last_issued_card_token = self.last_issued_card_token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_card_token": source_card_token,
                "token": token,
            }
        )
        if card_tokens is not UNSET:
            field_dict["card_tokens"] = card_tokens
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if last_issued_card_token is not UNSET:
            field_dict["last_issued_card_token"] = last_issued_card_token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_card_token = d.pop("source_card_token")

        token = d.pop("token")

        card_tokens = cast(list[str], d.pop("card_tokens", UNSET))

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        last_issued_card_token = d.pop("last_issued_card_token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        user_token = d.pop("user_token", UNSET)

        card_group = cls(
            source_card_token=source_card_token,
            token=token,
            card_tokens=card_tokens,
            created_time=created_time,
            last_issued_card_token=last_issued_card_token,
            updated_time=updated_time,
            user_token=user_token,
        )

        card_group.additional_properties = d
        return card_group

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
