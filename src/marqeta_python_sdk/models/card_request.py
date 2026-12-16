from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.activation_actions import ActivationActions
    from ..models.card_fulfillment_request import CardFulfillmentRequest
    from ..models.card_request_metadata import CardRequestMetadata
    from ..models.expiration_offset import ExpirationOffset


T = TypeVar("T", bound="CardRequest")


@_attrs_define
class CardRequest:
    """
    Attributes:
        card_product_token (str):
        user_token (str):
        account_token (str | Unset):
        activation_actions (ActivationActions | Unset): Defines actions to execute when the card is activated.
            The fields in this object are mutually exclusive.
        bulk_issuance_token (str | Unset):
        copy_pin_from_source_card (bool | Unset): Copy PIN from source card during reissuance. Default is true.
        expedite (bool | Unset):  Default: False.
        expiration_offset (ExpirationOffset | Unset):
        fulfillment (CardFulfillmentRequest | Unset):
        generate_new_pan (bool | Unset): Generate new PAN when reissuing card. Can only be used with
            reissue_pan_from_card_token. Default is false.
        metadata (CardRequestMetadata | Unset):
        new_pan_from_card_token (str | Unset):
        reissue_pan_from_card_token (str | Unset):
        token (str | Unset):
        translate_pin_from_card_token (str | Unset):
    """

    card_product_token: str
    user_token: str
    account_token: str | Unset = UNSET
    activation_actions: ActivationActions | Unset = UNSET
    bulk_issuance_token: str | Unset = UNSET
    copy_pin_from_source_card: bool | Unset = UNSET
    expedite: bool | Unset = False
    expiration_offset: ExpirationOffset | Unset = UNSET
    fulfillment: CardFulfillmentRequest | Unset = UNSET
    generate_new_pan: bool | Unset = UNSET
    metadata: CardRequestMetadata | Unset = UNSET
    new_pan_from_card_token: str | Unset = UNSET
    reissue_pan_from_card_token: str | Unset = UNSET
    token: str | Unset = UNSET
    translate_pin_from_card_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_product_token = self.card_product_token

        user_token = self.user_token

        account_token = self.account_token

        activation_actions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.activation_actions, Unset):
            activation_actions = self.activation_actions.to_dict()

        bulk_issuance_token = self.bulk_issuance_token

        copy_pin_from_source_card = self.copy_pin_from_source_card

        expedite = self.expedite

        expiration_offset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiration_offset, Unset):
            expiration_offset = self.expiration_offset.to_dict()

        fulfillment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fulfillment, Unset):
            fulfillment = self.fulfillment.to_dict()

        generate_new_pan = self.generate_new_pan

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        new_pan_from_card_token = self.new_pan_from_card_token

        reissue_pan_from_card_token = self.reissue_pan_from_card_token

        token = self.token

        translate_pin_from_card_token = self.translate_pin_from_card_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_product_token": card_product_token,
                "user_token": user_token,
            }
        )
        if account_token is not UNSET:
            field_dict["account_token"] = account_token
        if activation_actions is not UNSET:
            field_dict["activation_actions"] = activation_actions
        if bulk_issuance_token is not UNSET:
            field_dict["bulk_issuance_token"] = bulk_issuance_token
        if copy_pin_from_source_card is not UNSET:
            field_dict["copy_pin_from_source_card"] = copy_pin_from_source_card
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if expiration_offset is not UNSET:
            field_dict["expiration_offset"] = expiration_offset
        if fulfillment is not UNSET:
            field_dict["fulfillment"] = fulfillment
        if generate_new_pan is not UNSET:
            field_dict["generate_new_pan"] = generate_new_pan
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if new_pan_from_card_token is not UNSET:
            field_dict["new_pan_from_card_token"] = new_pan_from_card_token
        if reissue_pan_from_card_token is not UNSET:
            field_dict["reissue_pan_from_card_token"] = reissue_pan_from_card_token
        if token is not UNSET:
            field_dict["token"] = token
        if translate_pin_from_card_token is not UNSET:
            field_dict["translate_pin_from_card_token"] = translate_pin_from_card_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.activation_actions import ActivationActions
        from ..models.card_fulfillment_request import CardFulfillmentRequest
        from ..models.card_request_metadata import CardRequestMetadata
        from ..models.expiration_offset import ExpirationOffset

        d = dict(src_dict)
        card_product_token = d.pop("card_product_token")

        user_token = d.pop("user_token")

        account_token = d.pop("account_token", UNSET)

        _activation_actions = d.pop("activation_actions", UNSET)
        activation_actions: ActivationActions | Unset
        if isinstance(_activation_actions, Unset):
            activation_actions = UNSET
        else:
            activation_actions = ActivationActions.from_dict(_activation_actions)

        bulk_issuance_token = d.pop("bulk_issuance_token", UNSET)

        copy_pin_from_source_card = d.pop("copy_pin_from_source_card", UNSET)

        expedite = d.pop("expedite", UNSET)

        _expiration_offset = d.pop("expiration_offset", UNSET)
        expiration_offset: ExpirationOffset | Unset
        if isinstance(_expiration_offset, Unset):
            expiration_offset = UNSET
        else:
            expiration_offset = ExpirationOffset.from_dict(_expiration_offset)

        _fulfillment = d.pop("fulfillment", UNSET)
        fulfillment: CardFulfillmentRequest | Unset
        if isinstance(_fulfillment, Unset):
            fulfillment = UNSET
        else:
            fulfillment = CardFulfillmentRequest.from_dict(_fulfillment)

        generate_new_pan = d.pop("generate_new_pan", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CardRequestMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CardRequestMetadata.from_dict(_metadata)

        new_pan_from_card_token = d.pop("new_pan_from_card_token", UNSET)

        reissue_pan_from_card_token = d.pop("reissue_pan_from_card_token", UNSET)

        token = d.pop("token", UNSET)

        translate_pin_from_card_token = d.pop("translate_pin_from_card_token", UNSET)

        card_request = cls(
            card_product_token=card_product_token,
            user_token=user_token,
            account_token=account_token,
            activation_actions=activation_actions,
            bulk_issuance_token=bulk_issuance_token,
            copy_pin_from_source_card=copy_pin_from_source_card,
            expedite=expedite,
            expiration_offset=expiration_offset,
            fulfillment=fulfillment,
            generate_new_pan=generate_new_pan,
            metadata=metadata,
            new_pan_from_card_token=new_pan_from_card_token,
            reissue_pan_from_card_token=reissue_pan_from_card_token,
            token=token,
            translate_pin_from_card_token=translate_pin_from_card_token,
        )

        card_request.additional_properties = d
        return card_request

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
