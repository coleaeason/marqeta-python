from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.strong_customer_authentication_model_acquirer_exemption import (
    StrongCustomerAuthenticationModelAcquirerExemption,
)
from ..models.strong_customer_authentication_model_issuer_exemption import (
    StrongCustomerAuthenticationModelIssuerExemption,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StrongCustomerAuthenticationModel")


@_attrs_define
class StrongCustomerAuthenticationModel:
    """Strong Customer Authentication information for contactless transactions

    Attributes:
        acquirer_exemption (StrongCustomerAuthenticationModelAcquirerExemption | Unset): Acquirer exemption type for the
            transaction
        issuer_exemption (StrongCustomerAuthenticationModelIssuerExemption | Unset): Issuer exemption type for the
            transaction
    """

    acquirer_exemption: StrongCustomerAuthenticationModelAcquirerExemption | Unset = UNSET
    issuer_exemption: StrongCustomerAuthenticationModelIssuerExemption | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acquirer_exemption: str | Unset = UNSET
        if not isinstance(self.acquirer_exemption, Unset):
            acquirer_exemption = self.acquirer_exemption.value

        issuer_exemption: str | Unset = UNSET
        if not isinstance(self.issuer_exemption, Unset):
            issuer_exemption = self.issuer_exemption.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if acquirer_exemption is not UNSET:
            field_dict["acquirer_exemption"] = acquirer_exemption
        if issuer_exemption is not UNSET:
            field_dict["issuer_exemption"] = issuer_exemption

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _acquirer_exemption = d.pop("acquirer_exemption", UNSET)
        acquirer_exemption: StrongCustomerAuthenticationModelAcquirerExemption | Unset
        if isinstance(_acquirer_exemption, Unset):
            acquirer_exemption = UNSET
        else:
            acquirer_exemption = StrongCustomerAuthenticationModelAcquirerExemption(_acquirer_exemption)

        _issuer_exemption = d.pop("issuer_exemption", UNSET)
        issuer_exemption: StrongCustomerAuthenticationModelIssuerExemption | Unset
        if isinstance(_issuer_exemption, Unset):
            issuer_exemption = UNSET
        else:
            issuer_exemption = StrongCustomerAuthenticationModelIssuerExemption(_issuer_exemption)

        strong_customer_authentication_model = cls(
            acquirer_exemption=acquirer_exemption,
            issuer_exemption=issuer_exemption,
        )

        strong_customer_authentication_model.additional_properties = d
        return strong_customer_authentication_model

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
