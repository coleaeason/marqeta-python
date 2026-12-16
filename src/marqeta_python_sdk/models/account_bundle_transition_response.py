from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_bundle_transition_response_transition_state import AccountBundleTransitionResponseTransitionState

T = TypeVar("T", bound="AccountBundleTransitionResponse")


@_attrs_define
class AccountBundleTransitionResponse:
    """The credit account bundle transition.

    Attributes:
        account_token (str): Unique identifier of the credit account for which to transition a bundle.
        new_bundle_token (str): Bundle token to which the credit account transitioned.
        original_bundle_token (str): Bundle token prior to transition.
        token (str): Unique identifier of the credit account bundle transition.
        transition_state (AccountBundleTransitionResponseTransitionState): State of the bundle transition. COMPLETED is
            a terminal state (we have finished transitioning it to the new bundle), and REQUESTED/PROCESSING means the
            transition is pending.
        updated_time (datetime.datetime): Date and time when the transition record was last updated on Marqeta's credit
            platform, in UTC.
    """

    account_token: str
    new_bundle_token: str
    original_bundle_token: str
    token: str
    transition_state: AccountBundleTransitionResponseTransitionState
    updated_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_token = self.account_token

        new_bundle_token = self.new_bundle_token

        original_bundle_token = self.original_bundle_token

        token = self.token

        transition_state = self.transition_state.value

        updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_token": account_token,
                "new_bundle_token": new_bundle_token,
                "original_bundle_token": original_bundle_token,
                "token": token,
                "transition_state": transition_state,
                "updated_time": updated_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_token = d.pop("account_token")

        new_bundle_token = d.pop("new_bundle_token")

        original_bundle_token = d.pop("original_bundle_token")

        token = d.pop("token")

        transition_state = AccountBundleTransitionResponseTransitionState(d.pop("transition_state"))

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        account_bundle_transition_response = cls(
            account_token=account_token,
            new_bundle_token=new_bundle_token,
            original_bundle_token=original_bundle_token,
            token=token,
            transition_state=transition_state,
            updated_time=updated_time,
        )

        account_bundle_transition_response.additional_properties = d
        return account_bundle_transition_response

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
