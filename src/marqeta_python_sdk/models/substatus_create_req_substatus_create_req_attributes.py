from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubstatusCreateReqSubstatusCreateReqAttributes")


@_attrs_define
class SubstatusCreateReqSubstatusCreateReqAttributes:
    """
    Attributes:
        key (str | Unset): The name of the attribute.

            Marqeta provides several preconfigured attributes, as described in the following list.

            * *chapter:* If the substatus is `BANKRUPTCY`, then the chapter attribute is required.
            `CHAPTER_9` is not applicable to a `USER` resource type.
            `CHAPTER_13` is not applicable to a `BUSINESS` resource type.

            * *military_start_date:* If the substatus is `SCRA`, then the military start date attribute is required.
            The 6% APR override will be applied from the time and date of account opening until the last statement period of
            the military start date.

            * *end_date:* If the substatus is `POWER_OF_ATTORNEY`, then the end date attribute is applicable.
            This specifies the date when the power of attorney document is no longer valid.

            * *poa_details:* If the substatus is `POWER_OF_ATTORNEY`, then the Power of Attorney details attribute is
            applicable.
            This attribute specifies the range of actions that the agent with Power of Attorney is able to perform on the
            account.
            By default the range is `UNRESTRICTED`.

            * *agent_name:* If the substatus is `POWER_OF_ATTORNEY`, then the agent name is required.
            This attribute specifies the name of the agent with Power of Attorney for the user.

            * *agent_address:* If the substatus is `POWER_OF_ATTORNEY`, then the agent address attribute is required.
            This attribute specifies the address of the agent with Power of Attorney for the user.

            * *agent_id_type:* If the substatus is `POWER_OF_ATTORNEY`, then the agent identification type attribute is
            required.
            This specifies the type of the identification method used to identify the agent with Power of Attorney for the
            user.

            * *agent_id_value:* If the substatus is `POWER_OF_ATTORNEY`, then the agent identification value attribute is
            required.
            This attribute specifies the value of the identification method used to identify the agent with Power of
            Attorney for the user.

            * *agent_id_expiration_date:* If the substatus is `POWER_OF_ATTORNEY`, then the attribute for the Power of
            Attorney identification expiration date attribute is required.
            This attribute specifies the expiration date of the identification method used to identify the agent with Power
            of Attorney for the user.
        value (str | Unset): The value of the attribute.
    """

    key: str | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        value = d.pop("value", UNSET)

        substatus_create_req_substatus_create_req_attributes = cls(
            key=key,
            value=value,
        )

        substatus_create_req_substatus_create_req_attributes.additional_properties = d
        return substatus_create_req_substatus_create_req_attributes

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
