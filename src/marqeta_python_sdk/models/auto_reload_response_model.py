from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.auto_reload_association import AutoReloadAssociation
    from ..models.order_scope import OrderScope


T = TypeVar("T", bound="AutoReloadResponseModel")


@_attrs_define
class AutoReloadResponseModel:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        currency_code (str):
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        order_scope (OrderScope): Defines the scope of the AutoReload, either GPA or MSA
        active (bool | Unset):  Default: True.
        association (AutoReloadAssociation | Unset): Specifies the scope of the auto reload.

            Input no more than one field.
            If no value is supplied, the auto reload applies at the program level.
        funding_source_address_token (str | Unset):
        funding_source_token (str | Unset): Required when order scope is GPA
        token (str | Unset):
    """

    created_time: datetime.datetime
    currency_code: str
    last_modified_time: datetime.datetime
    order_scope: OrderScope
    active: bool | Unset = True
    association: AutoReloadAssociation | Unset = UNSET
    funding_source_address_token: str | Unset = UNSET
    funding_source_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        last_modified_time = self.last_modified_time.isoformat()

        order_scope = self.order_scope.to_dict()

        active = self.active

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        funding_source_address_token = self.funding_source_address_token

        funding_source_token = self.funding_source_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "currency_code": currency_code,
                "last_modified_time": last_modified_time,
                "order_scope": order_scope,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if association is not UNSET:
            field_dict["association"] = association
        if funding_source_address_token is not UNSET:
            field_dict["funding_source_address_token"] = funding_source_address_token
        if funding_source_token is not UNSET:
            field_dict["funding_source_token"] = funding_source_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.auto_reload_association import AutoReloadAssociation
        from ..models.order_scope import OrderScope

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = d.pop("currency_code")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        order_scope = OrderScope.from_dict(d.pop("order_scope"))

        active = d.pop("active", UNSET)

        _association = d.pop("association", UNSET)
        association: AutoReloadAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = AutoReloadAssociation.from_dict(_association)

        funding_source_address_token = d.pop("funding_source_address_token", UNSET)

        funding_source_token = d.pop("funding_source_token", UNSET)

        token = d.pop("token", UNSET)

        auto_reload_response_model = cls(
            created_time=created_time,
            currency_code=currency_code,
            last_modified_time=last_modified_time,
            order_scope=order_scope,
            active=active,
            association=association,
            funding_source_address_token=funding_source_address_token,
            funding_source_token=funding_source_token,
            token=token,
        )

        auto_reload_response_model.additional_properties = d
        return auto_reload_response_model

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
