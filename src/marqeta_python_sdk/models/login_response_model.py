from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.access_token_response import AccessTokenResponse
    from ..models.user_card_holder_response import UserCardHolderResponse


T = TypeVar("T", bound="LoginResponseModel")


@_attrs_define
class LoginResponseModel:
    """
    Attributes:
        access_token (AccessTokenResponse | Unset): Contains a cardholder's login access information.
        user (UserCardHolderResponse | Unset): Contains information about a cardholder.
    """

    access_token: AccessTokenResponse | Unset = UNSET
    user: UserCardHolderResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_token: dict[str, Any] | Unset = UNSET
        if not isinstance(self.access_token, Unset):
            access_token = self.access_token.to_dict()

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if access_token is not UNSET:
            field_dict["access_token"] = access_token
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_token_response import AccessTokenResponse
        from ..models.user_card_holder_response import UserCardHolderResponse

        d = dict(src_dict)
        _access_token = d.pop("access_token", UNSET)
        access_token: AccessTokenResponse | Unset
        if isinstance(_access_token, Unset):
            access_token = UNSET
        else:
            access_token = AccessTokenResponse.from_dict(_access_token)

        _user = d.pop("user", UNSET)
        user: UserCardHolderResponse | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = UserCardHolderResponse.from_dict(_user)

        login_response_model = cls(
            access_token=access_token,
            user=user,
        )

        login_response_model.additional_properties = d
        return login_response_model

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
