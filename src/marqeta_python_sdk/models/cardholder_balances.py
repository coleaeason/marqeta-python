from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cardholder_balance import CardholderBalance
    from ..models.link import Link


T = TypeVar("T", bound="CardholderBalances")


@_attrs_define
class CardholderBalances:
    """
    Attributes:
        gpa (CardholderBalance): Returns general purpose account (GPA) balances for a user or business.
        links (list[Link]):
    """

    gpa: CardholderBalance
    links: list[Link]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gpa = self.gpa.to_dict()

        links = []
        for links_item_data in self.links:
            links_item = links_item_data.to_dict()
            links.append(links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gpa": gpa,
                "links": links,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cardholder_balance import CardholderBalance
        from ..models.link import Link

        d = dict(src_dict)
        gpa = CardholderBalance.from_dict(d.pop("gpa"))

        links = []
        _links = d.pop("links")
        for links_item_data in _links:
            links_item = Link.from_dict(links_item_data)

            links.append(links_item)

        cardholder_balances = cls(
            gpa=gpa,
            links=links,
        )

        cardholder_balances.additional_properties = d
        return cardholder_balances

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
