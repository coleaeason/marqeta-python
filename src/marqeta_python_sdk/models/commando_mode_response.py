from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commando_mode_enables import CommandoModeEnables
    from ..models.commando_mode_nested_transition import CommandoModeNestedTransition
    from ..models.real_time_standin_criteria import RealTimeStandinCriteria


T = TypeVar("T", bound="CommandoModeResponse")


@_attrs_define
class CommandoModeResponse:
    """
    Attributes:
        created_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        last_modified_time (datetime.datetime): yyyy-MM-ddTHH:mm:ssZ
        commando_mode_enables (CommandoModeEnables | Unset):
        current_state (CommandoModeNestedTransition | Unset):
        program_gateway_funding_source_token (str | Unset):
        real_time_standin_criteria (RealTimeStandinCriteria | Unset):
        token (str | Unset):
    """

    created_time: datetime.datetime
    last_modified_time: datetime.datetime
    commando_mode_enables: CommandoModeEnables | Unset = UNSET
    current_state: CommandoModeNestedTransition | Unset = UNSET
    program_gateway_funding_source_token: str | Unset = UNSET
    real_time_standin_criteria: RealTimeStandinCriteria | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_time = self.created_time.isoformat()

        last_modified_time = self.last_modified_time.isoformat()

        commando_mode_enables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.commando_mode_enables, Unset):
            commando_mode_enables = self.commando_mode_enables.to_dict()

        current_state: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_state, Unset):
            current_state = self.current_state.to_dict()

        program_gateway_funding_source_token = self.program_gateway_funding_source_token

        real_time_standin_criteria: dict[str, Any] | Unset = UNSET
        if not isinstance(self.real_time_standin_criteria, Unset):
            real_time_standin_criteria = self.real_time_standin_criteria.to_dict()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_time": created_time,
                "last_modified_time": last_modified_time,
            }
        )
        if commando_mode_enables is not UNSET:
            field_dict["commando_mode_enables"] = commando_mode_enables
        if current_state is not UNSET:
            field_dict["current_state"] = current_state
        if program_gateway_funding_source_token is not UNSET:
            field_dict["program_gateway_funding_source_token"] = program_gateway_funding_source_token
        if real_time_standin_criteria is not UNSET:
            field_dict["real_time_standin_criteria"] = real_time_standin_criteria
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commando_mode_enables import CommandoModeEnables
        from ..models.commando_mode_nested_transition import CommandoModeNestedTransition
        from ..models.real_time_standin_criteria import RealTimeStandinCriteria

        d = dict(src_dict)
        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        _commando_mode_enables = d.pop("commando_mode_enables", UNSET)
        commando_mode_enables: CommandoModeEnables | Unset
        if isinstance(_commando_mode_enables, Unset):
            commando_mode_enables = UNSET
        else:
            commando_mode_enables = CommandoModeEnables.from_dict(_commando_mode_enables)

        _current_state = d.pop("current_state", UNSET)
        current_state: CommandoModeNestedTransition | Unset
        if isinstance(_current_state, Unset):
            current_state = UNSET
        else:
            current_state = CommandoModeNestedTransition.from_dict(_current_state)

        program_gateway_funding_source_token = d.pop("program_gateway_funding_source_token", UNSET)

        _real_time_standin_criteria = d.pop("real_time_standin_criteria", UNSET)
        real_time_standin_criteria: RealTimeStandinCriteria | Unset
        if isinstance(_real_time_standin_criteria, Unset):
            real_time_standin_criteria = UNSET
        else:
            real_time_standin_criteria = RealTimeStandinCriteria.from_dict(_real_time_standin_criteria)

        token = d.pop("token", UNSET)

        commando_mode_response = cls(
            created_time=created_time,
            last_modified_time=last_modified_time,
            commando_mode_enables=commando_mode_enables,
            current_state=current_state,
            program_gateway_funding_source_token=program_gateway_funding_source_token,
            real_time_standin_criteria=real_time_standin_criteria,
            token=token,
        )

        commando_mode_response.additional_properties = d
        return commando_mode_response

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
