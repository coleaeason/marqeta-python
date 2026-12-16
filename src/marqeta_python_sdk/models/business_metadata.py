from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_metadata_metadata import BusinessMetadataMetadata


T = TypeVar("T", bound="BusinessMetadata")


@_attrs_define
class BusinessMetadata:
    """Contains customer-provided information about the business that funded the transaction.

    Attributes:
        metadata (BusinessMetadataMetadata | Unset): Associates customer-provided metadata with the business.
    """

    metadata: BusinessMetadataMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_metadata_metadata import BusinessMetadataMetadata

        d = dict(src_dict)
        _metadata = d.pop("metadata", UNSET)
        metadata: BusinessMetadataMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = BusinessMetadataMetadata.from_dict(_metadata)

        business_metadata = cls(
            metadata=metadata,
        )

        business_metadata.additional_properties = d
        return business_metadata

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
