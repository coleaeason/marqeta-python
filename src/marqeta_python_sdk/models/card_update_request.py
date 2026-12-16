from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_fulfillment_request import CardFulfillmentRequest
    from ..models.card_update_request_metadata import CardUpdateRequestMetadata


T = TypeVar("T", bound="CardUpdateRequest")


@_attrs_define
class CardUpdateRequest:
    """
    Attributes:
        token (str):
        expedite (bool | Unset):  Default: False.
        fulfillment (CardFulfillmentRequest | Unset):
        metadata (CardUpdateRequestMetadata | Unset):
        user_token (str | Unset):
    """

    token: str
    expedite: bool | Unset = False
    fulfillment: CardFulfillmentRequest | Unset = UNSET
    metadata: CardUpdateRequestMetadata | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        expedite = self.expedite

        fulfillment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fulfillment, Unset):
            fulfillment = self.fulfillment.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
            }
        )
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if fulfillment is not UNSET:
            field_dict["fulfillment"] = fulfillment
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_fulfillment_request import CardFulfillmentRequest
        from ..models.card_update_request_metadata import CardUpdateRequestMetadata

        d = dict(src_dict)
        token = d.pop("token")

        expedite = d.pop("expedite", UNSET)

        _fulfillment = d.pop("fulfillment", UNSET)
        fulfillment: CardFulfillmentRequest | Unset
        if isinstance(_fulfillment, Unset):
            fulfillment = UNSET
        else:
            fulfillment = CardFulfillmentRequest.from_dict(_fulfillment)

        _metadata = d.pop("metadata", UNSET)
        metadata: CardUpdateRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CardUpdateRequestMetadata.from_dict(_metadata)

        user_token = d.pop("user_token", UNSET)

        card_update_request = cls(
            token=token,
            expedite=expedite,
            fulfillment=fulfillment,
            metadata=metadata,
            user_token=user_token,
        )

        card_update_request.additional_properties = d
        return card_update_request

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
