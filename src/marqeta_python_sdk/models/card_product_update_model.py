from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_product_config import CardProductConfig


T = TypeVar("T", bound="CardProductUpdateModel")


@_attrs_define
class CardProductUpdateModel:
    """
    Attributes:
        active (bool | Unset):  Default: False.
        config (CardProductConfig | Unset):
        end_date (datetime.date | Unset): yyyy-MM-dd
        name (str | Unset):
        start_date (datetime.date | Unset): yyyy-MM-dd
    """

    active: bool | Unset = False
    config: CardProductConfig | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    name: str | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        name = self.name

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if config is not UNSET:
            field_dict["config"] = config
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if name is not UNSET:
            field_dict["name"] = name
        if start_date is not UNSET:
            field_dict["start_date"] = start_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_product_config import CardProductConfig

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        _config = d.pop("config", UNSET)
        config: CardProductConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = CardProductConfig.from_dict(_config)

        _end_date = d.pop("end_date", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date, Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)

        name = d.pop("name", UNSET)

        _start_date = d.pop("start_date", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date, Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)

        card_product_update_model = cls(
            active=active,
            config=config,
            end_date=end_date,
            name=name,
            start_date=start_date,
        )

        card_product_update_model.additional_properties = d
        return card_product_update_model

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
