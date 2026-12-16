from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fee_model import FeeModel


T = TypeVar("T", bound="FeeTransferRequest")


@_attrs_define
class FeeTransferRequest:
    """
    Attributes:
        business_token (str): Required if 'user_token' is null
        fees (list[FeeModel]):
        user_token (str): Required if 'business_token' is null
        tags (str | Unset):
        token (str | Unset):
    """

    business_token: str
    fees: list[FeeModel]
    user_token: str
    tags: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        business_token = self.business_token

        fees = []
        for fees_item_data in self.fees:
            fees_item = fees_item_data.to_dict()
            fees.append(fees_item)

        user_token = self.user_token

        tags = self.tags

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "business_token": business_token,
                "fees": fees,
                "user_token": user_token,
            }
        )
        if tags is not UNSET:
            field_dict["tags"] = tags
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fee_model import FeeModel

        d = dict(src_dict)
        business_token = d.pop("business_token")

        fees = []
        _fees = d.pop("fees")
        for fees_item_data in _fees:
            fees_item = FeeModel.from_dict(fees_item_data)

            fees.append(fees_item)

        user_token = d.pop("user_token")

        tags = d.pop("tags", UNSET)

        token = d.pop("token", UNSET)

        fee_transfer_request = cls(
            business_token=business_token,
            fees=fees,
            user_token=user_token,
            tags=tags,
            token=token,
        )

        fee_transfer_request.additional_properties = d
        return fee_transfer_request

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
