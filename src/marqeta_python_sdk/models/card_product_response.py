from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_product_config import CardProductConfig


T = TypeVar("T", bound="CardProductResponse")


@_attrs_define
class CardProductResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        name (str):
        start_date (datetime.date): yyyy-MM-dd
        active (bool | Unset):  Default: False.
        config (CardProductConfig | Unset):
        end_date (datetime.date | Unset): yyyy-MM-dd
        token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    name: str
    start_date: datetime.date
    active: bool | Unset = False
    config: CardProductConfig | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        name = self.name

        start_date = self.start_date.isoformat()

        active = self.active

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
                "name": name,
                "start_date": start_date,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if config is not UNSET:
            field_dict["config"] = config
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_product_config import CardProductConfig

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        name = d.pop("name")

        start_date = datetime.date.fromisoformat(d.pop("start_date"))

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

        token = d.pop("token", UNSET)

        card_product_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            name=name,
            start_date=start_date,
            active=active,
            config=config,
            end_date=end_date,
            token=token,
        )

        card_product_response.additional_properties = d
        return card_product_response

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
