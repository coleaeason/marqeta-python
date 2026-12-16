from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.expiration_offset import ExpirationOffset
    from ..models.fulfillment_request import FulfillmentRequest
    from ..models.user_association import UserAssociation


T = TypeVar("T", bound="BulkIssuanceRequest")


@_attrs_define
class BulkIssuanceRequest:
    """
    Attributes:
        card_allocation (int):
        card_product_token (str):
        fulfillment (FulfillmentRequest):
        token (str):
        expedite (bool | Unset):  Default: False.
        expiration_offset (ExpirationOffset | Unset):
        name_line_1_numeric_postfix (bool | Unset):  Default: False.
        name_line_1_random_postfix (bool | Unset):  Default: False.
        user_association (UserAssociation | Unset):
    """

    card_allocation: int
    card_product_token: str
    fulfillment: FulfillmentRequest
    token: str
    expedite: bool | Unset = False
    expiration_offset: ExpirationOffset | Unset = UNSET
    name_line_1_numeric_postfix: bool | Unset = False
    name_line_1_random_postfix: bool | Unset = False
    user_association: UserAssociation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_allocation = self.card_allocation

        card_product_token = self.card_product_token

        fulfillment = self.fulfillment.to_dict()

        token = self.token

        expedite = self.expedite

        expiration_offset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiration_offset, Unset):
            expiration_offset = self.expiration_offset.to_dict()

        name_line_1_numeric_postfix = self.name_line_1_numeric_postfix

        name_line_1_random_postfix = self.name_line_1_random_postfix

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
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if expiration_offset is not UNSET:
            field_dict["expiration_offset"] = expiration_offset
        if name_line_1_numeric_postfix is not UNSET:
            field_dict["name_line_1_numeric_postfix"] = name_line_1_numeric_postfix
        if name_line_1_random_postfix is not UNSET:
            field_dict["name_line_1_random_postfix"] = name_line_1_random_postfix
        if user_association is not UNSET:
            field_dict["user_association"] = user_association

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expiration_offset import ExpirationOffset
        from ..models.fulfillment_request import FulfillmentRequest
        from ..models.user_association import UserAssociation

        d = dict(src_dict)
        card_allocation = d.pop("card_allocation")

        card_product_token = d.pop("card_product_token")

        fulfillment = FulfillmentRequest.from_dict(d.pop("fulfillment"))

        token = d.pop("token")

        expedite = d.pop("expedite", UNSET)

        _expiration_offset = d.pop("expiration_offset", UNSET)
        expiration_offset: ExpirationOffset | Unset
        if isinstance(_expiration_offset, Unset):
            expiration_offset = UNSET
        else:
            expiration_offset = ExpirationOffset.from_dict(_expiration_offset)

        name_line_1_numeric_postfix = d.pop("name_line_1_numeric_postfix", UNSET)

        name_line_1_random_postfix = d.pop("name_line_1_random_postfix", UNSET)

        _user_association = d.pop("user_association", UNSET)
        user_association: UserAssociation | Unset
        if isinstance(_user_association, Unset):
            user_association = UNSET
        else:
            user_association = UserAssociation.from_dict(_user_association)

        bulk_issuance_request = cls(
            card_allocation=card_allocation,
            card_product_token=card_product_token,
            fulfillment=fulfillment,
            token=token,
            expedite=expedite,
            expiration_offset=expiration_offset,
            name_line_1_numeric_postfix=name_line_1_numeric_postfix,
            name_line_1_random_postfix=name_line_1_random_postfix,
            user_association=user_association,
        )

        bulk_issuance_request.additional_properties = d
        return bulk_issuance_request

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
