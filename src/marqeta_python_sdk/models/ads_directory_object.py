from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_entity import AdsEntity


T = TypeVar("T", bound="AdsDirectoryObject")


@_attrs_define
class AdsDirectoryObject:
    """Directory object associated with the Visa Alias.

    Attributes:
        directory_name (str | Unset): The directory name for the Visa Alias.
        entities (list[AdsEntity] | Unset): List of entities associated with the directory.
    """

    directory_name: str | Unset = UNSET
    entities: list[AdsEntity] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        directory_name = self.directory_name

        entities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entities, Unset):
            entities = []
            for entities_item_data in self.entities:
                entities_item = entities_item_data.to_dict()
                entities.append(entities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if directory_name is not UNSET:
            field_dict["directoryName"] = directory_name
        if entities is not UNSET:
            field_dict["entities"] = entities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_entity import AdsEntity

        d = dict(src_dict)
        directory_name = d.pop("directoryName", UNSET)

        _entities = d.pop("entities", UNSET)
        entities: list[AdsEntity] | Unset = UNSET
        if _entities is not UNSET:
            entities = []
            for entities_item_data in _entities:
                entities_item = AdsEntity.from_dict(entities_item_data)

                entities.append(entities_item)

        ads_directory_object = cls(
            directory_name=directory_name,
            entities=entities,
        )

        ads_directory_object.additional_properties = d
        return ads_directory_object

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
