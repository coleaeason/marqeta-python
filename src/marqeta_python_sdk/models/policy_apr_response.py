from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_purchase_response import PolicyAprPurchaseResponse


T = TypeVar("T", bound="PolicyAprResponse")


@_attrs_define
class PolicyAprResponse:
    """Contains information on an APR policy.

    Attributes:
        created_time (datetime.datetime | Unset): Date and time when the APR policy was created on Marqeta's credit
            platform, in UTC.
        description (str | Unset): Description of the APR policy.
        effective_date (datetime.date | Unset): Date the APR goes into effect, in UTC.
        name (str | Unset): Name of the APR policy.
        purchases (PolicyAprPurchaseResponse | Unset): Contains information on the pricing strategy for purchases.
        token (str | Unset): Unique identifier of the APR policy.
        updated_time (datetime.datetime | Unset): Date and time when the APR policy was last updated on Marqeta's credit
            platform, in UTC.
    """

    created_time: datetime.datetime | Unset = UNSET
    description: str | Unset = UNSET
    effective_date: datetime.date | Unset = UNSET
    name: str | Unset = UNSET
    purchases: PolicyAprPurchaseResponse | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        description = self.description

        effective_date: str | Unset = UNSET
        if not isinstance(self.effective_date, Unset):
            effective_date = self.effective_date.isoformat()

        name = self.name

        purchases: dict[str, Any] | Unset = UNSET
        if not isinstance(self.purchases, Unset):
            purchases = self.purchases.to_dict()

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if description is not UNSET:
            field_dict["description"] = description
        if effective_date is not UNSET:
            field_dict["effective_date"] = effective_date
        if name is not UNSET:
            field_dict["name"] = name
        if purchases is not UNSET:
            field_dict["purchases"] = purchases
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_purchase_response import PolicyAprPurchaseResponse

        d = dict(src_dict)
        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        description = d.pop("description", UNSET)

        _effective_date = d.pop("effective_date", UNSET)
        effective_date: datetime.date | Unset
        if isinstance(_effective_date, Unset):
            effective_date = UNSET
        else:
            effective_date = datetime.date.fromisoformat(_effective_date)

        name = d.pop("name", UNSET)

        _purchases = d.pop("purchases", UNSET)
        purchases: PolicyAprPurchaseResponse | Unset
        if isinstance(_purchases, Unset):
            purchases = UNSET
        else:
            purchases = PolicyAprPurchaseResponse.from_dict(_purchases)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        policy_apr_response = cls(
            created_time=created_time,
            description=description,
            effective_date=effective_date,
            name=name,
            purchases=purchases,
            token=token,
            updated_time=updated_time,
        )

        policy_apr_response.additional_properties = d
        return policy_apr_response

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
