from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ads_alias_resolve_request_alias_type import AdsAliasResolveRequestAliasType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_alias_inquiry_filter import AdsAliasInquiryFilter
    from ..models.ads_alias_inquiry_user_details import AdsAliasInquiryUserDetails
    from ..models.ads_transaction_detail import AdsTransactionDetail


T = TypeVar("T", bound="AdsAliasResolveRequest")


@_attrs_define
class AdsAliasResolveRequest:
    """Request object to resolve one or more Visa Aliases.

    Attributes:
        alias_type (AdsAliasResolveRequestAliasType): Type of Visa Alias in the Alias Directory Service (ADS) profile.
            Visa supports phone and email as Visa Alias types that can be used in place of sensitive payment credentials
            details.
        alias_value (str): Visa Alias value, which can be an email, a phone number, ID of an alias directory, or a
            payname.

            If a phone number is used for the Visa Alias, it must follow ITU-T E.164 (2010) number structure.
            *NOTE:* In the E.164 format, the "+" sign is not included.
        filters (list[AdsAliasInquiryFilter] | Unset): List of filters to apply in the request for Visa Alias
            resolution.
        transaction_details (AdsTransactionDetail | Unset): Details of the transaction associated with the Alias.
        user_details (AdsAliasInquiryUserDetails | Unset): Details of the user requesting the Visa Alias information.
            The information must not contain personal identifiable information (PII).
    """

    alias_type: AdsAliasResolveRequestAliasType
    alias_value: str
    filters: list[AdsAliasInquiryFilter] | Unset = UNSET
    transaction_details: AdsTransactionDetail | Unset = UNSET
    user_details: AdsAliasInquiryUserDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias_type = self.alias_type.value

        alias_value = self.alias_value

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        transaction_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_details, Unset):
            transaction_details = self.transaction_details.to_dict()

        user_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user_details, Unset):
            user_details = self.user_details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aliasType": alias_type,
                "aliasValue": alias_value,
            }
        )
        if filters is not UNSET:
            field_dict["filters"] = filters
        if transaction_details is not UNSET:
            field_dict["transactionDetails"] = transaction_details
        if user_details is not UNSET:
            field_dict["userDetails"] = user_details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ads_alias_inquiry_filter import AdsAliasInquiryFilter
        from ..models.ads_alias_inquiry_user_details import AdsAliasInquiryUserDetails
        from ..models.ads_transaction_detail import AdsTransactionDetail

        d = dict(src_dict)
        alias_type = AdsAliasResolveRequestAliasType(d.pop("aliasType"))

        alias_value = d.pop("aliasValue")

        _filters = d.pop("filters", UNSET)
        filters: list[AdsAliasInquiryFilter] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = AdsAliasInquiryFilter.from_dict(filters_item_data)

                filters.append(filters_item)

        _transaction_details = d.pop("transactionDetails", UNSET)
        transaction_details: AdsTransactionDetail | Unset
        if isinstance(_transaction_details, Unset):
            transaction_details = UNSET
        else:
            transaction_details = AdsTransactionDetail.from_dict(_transaction_details)

        _user_details = d.pop("userDetails", UNSET)
        user_details: AdsAliasInquiryUserDetails | Unset
        if isinstance(_user_details, Unset):
            user_details = UNSET
        else:
            user_details = AdsAliasInquiryUserDetails.from_dict(_user_details)

        ads_alias_resolve_request = cls(
            alias_type=alias_type,
            alias_value=alias_value,
            filters=filters,
            transaction_details=transaction_details,
            user_details=user_details,
        )

        ads_alias_resolve_request.additional_properties = d
        return ads_alias_resolve_request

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
