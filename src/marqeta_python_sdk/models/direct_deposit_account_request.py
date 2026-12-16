from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.direct_deposit_account_request_type import DirectDepositAccountRequestType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.customer_due_diligence_request import CustomerDueDiligenceRequest


T = TypeVar("T", bound="DirectDepositAccountRequest")


@_attrs_define
class DirectDepositAccountRequest:
    """
    Attributes:
        allow_immediate_credit (bool | Unset):  Default: False.
        business_token (str | Unset): Required if 'user_token' is null
        customer_due_diligence (list[CustomerDueDiligenceRequest] | Unset): Required if account type = Checking
        token (str | Unset):
        type_ (DirectDepositAccountRequestType | Unset):
        user_token (str | Unset): Required if 'business_token' is null
    """

    allow_immediate_credit: bool | Unset = False
    business_token: str | Unset = UNSET
    customer_due_diligence: list[CustomerDueDiligenceRequest] | Unset = UNSET
    token: str | Unset = UNSET
    type_: DirectDepositAccountRequestType | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_immediate_credit = self.allow_immediate_credit

        business_token = self.business_token

        customer_due_diligence: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.customer_due_diligence, Unset):
            customer_due_diligence = []
            for customer_due_diligence_item_data in self.customer_due_diligence:
                customer_due_diligence_item = customer_due_diligence_item_data.to_dict()
                customer_due_diligence.append(customer_due_diligence_item)

        token = self.token

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allow_immediate_credit is not UNSET:
            field_dict["allow_immediate_credit"] = allow_immediate_credit
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if customer_due_diligence is not UNSET:
            field_dict["customer_due_diligence"] = customer_due_diligence
        if token is not UNSET:
            field_dict["token"] = token
        if type_ is not UNSET:
            field_dict["type"] = type_
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_due_diligence_request import CustomerDueDiligenceRequest

        d = dict(src_dict)
        allow_immediate_credit = d.pop("allow_immediate_credit", UNSET)

        business_token = d.pop("business_token", UNSET)

        _customer_due_diligence = d.pop("customer_due_diligence", UNSET)
        customer_due_diligence: list[CustomerDueDiligenceRequest] | Unset = UNSET
        if _customer_due_diligence is not UNSET:
            customer_due_diligence = []
            for customer_due_diligence_item_data in _customer_due_diligence:
                customer_due_diligence_item = CustomerDueDiligenceRequest.from_dict(customer_due_diligence_item_data)

                customer_due_diligence.append(customer_due_diligence_item)

        token = d.pop("token", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: DirectDepositAccountRequestType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DirectDepositAccountRequestType(_type_)

        user_token = d.pop("user_token", UNSET)

        direct_deposit_account_request = cls(
            allow_immediate_credit=allow_immediate_credit,
            business_token=business_token,
            customer_due_diligence=customer_due_diligence,
            token=token,
            type_=type_,
            user_token=user_token,
        )

        direct_deposit_account_request.additional_properties = d
        return direct_deposit_account_request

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
