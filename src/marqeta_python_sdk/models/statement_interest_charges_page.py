from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.statement_interest_charge import StatementInterestCharge


T = TypeVar("T", bound="StatementInterestChargesPage")


@_attrs_define
class StatementInterestChargesPage:
    """Return paginated statement interest charges.

    Attributes:
        account_token (str): Unique identifier of the credit account on which the statement interest charge is
            generated.
        data (list[StatementInterestCharge]): Contains one or more interest charges on a statement.
        statement_summary_token (str): Unique identifier of the statement summary.
    """

    account_token: str
    data: list[StatementInterestCharge]
    statement_summary_token: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        statement_summary_token = self.statement_summary_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "data": data,
                "statement_summary_token": statement_summary_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statement_interest_charge import StatementInterestCharge

        d = dict(src_dict)
        account_token = d.pop("account_token")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = StatementInterestCharge.from_dict(data_item_data)

            data.append(data_item)

        statement_summary_token = d.pop("statement_summary_token")

        statement_interest_charges_page = cls(
            account_token=account_token,
            data=data,
            statement_summary_token=statement_summary_token,
        )

        statement_interest_charges_page.additional_properties = d
        return statement_interest_charges_page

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
