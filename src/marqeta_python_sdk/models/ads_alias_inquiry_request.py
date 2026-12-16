from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ads_alias_inquiry_filter import AdsAliasInquiryFilter
    from ..models.ads_alias_inquiry_user_details import AdsAliasInquiryUserDetails
    from ..models.ads_transaction_detail import AdsTransactionDetail


T = TypeVar("T", bound="AdsAliasInquiryRequest")


@_attrs_define
class AdsAliasInquiryRequest:
    """Request object that checks for Visa Aliases that are available for alias resolution.
    One or more Visa Aliases may be available.

        Attributes:
            aliases (list[str]): List of Visa Aliases to check for availability.
            filters (list[AdsAliasInquiryFilter] | Unset): List of filters to apply in the request to check Visa Alias
                availability.
            transaction_details (AdsTransactionDetail | Unset): Details of the transaction associated with the Alias.
            user_details (AdsAliasInquiryUserDetails | Unset): Details of the user requesting the Visa Alias information.
                The information must not contain personal identifiable information (PII).
    """

    aliases: list[str]
    filters: list[AdsAliasInquiryFilter] | Unset = UNSET
    transaction_details: AdsTransactionDetail | Unset = UNSET
    user_details: AdsAliasInquiryUserDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aliases = self.aliases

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
                "aliases": aliases,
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
        aliases = cast(list[str], d.pop("aliases"))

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

        ads_alias_inquiry_request = cls(
            aliases=aliases,
            filters=filters,
            transaction_details=transaction_details,
            user_details=user_details,
        )

        ads_alias_inquiry_request.additional_properties = d
        return ads_alias_inquiry_request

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
