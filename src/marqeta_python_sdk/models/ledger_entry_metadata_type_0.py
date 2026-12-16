from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LedgerEntryMetadataType0")


@_attrs_define
class LedgerEntryMetadataType0:
    """Contains key-value pairs with additional information about the ledger entry.

    For `DECLINED` and `ERROR` status ledger entries, this field contains diagnostic information extracted from the
    transaction gateway response:

    * `funding.gatewayLog.message` - Gateway decline or error message
    * `funding.gatewayLog.timedOut` - Whether the gateway request timed out ("true" or "false")
    * `funding.gateway.response.code` - Gateway HTTP response code
    * `funding.gateway.response.data.jitFunding.memo` - Additional context from JIT funding
    * `funding.gateway.response.data.jitFunding.declineReason` - Specific decline reason (e.g., "INSUFFICIENT_FUNDS",
    "CARD_EXPIRED")

    This field is `null` for successful transactions with `PENDING` or `POSTED` status.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ledger_entry_metadata_type_0 = cls()

        ledger_entry_metadata_type_0.additional_properties = d
        return ledger_entry_metadata_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
