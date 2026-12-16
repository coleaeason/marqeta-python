from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_document_asset_ur_ls import PolicyDocumentAssetURLs


T = TypeVar("T", bound="AccountDocumentResponse")


@_attrs_define
class AccountDocumentResponse:
    """Account document response.

    Attributes:
        accepted_at (datetime.datetime | Unset): Date and time when the user accepted the document on Marqeta's credit
            platform, in UTC.
        asset_token (str | Unset): Unique identifier of the document on a credit account.
        asset_urls (PolicyDocumentAssetURLs | Unset): Contains one or more URLs for an asset.
        effective_from (datetime.datetime | Unset): Date and time when the document goes into effect on Marqeta's credit
            platform, in UTC.
    """

    accepted_at: datetime.datetime | Unset = UNSET
    asset_token: str | Unset = UNSET
    asset_urls: PolicyDocumentAssetURLs | Unset = UNSET
    effective_from: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted_at: str | Unset = UNSET
        if not isinstance(self.accepted_at, Unset):
            accepted_at = self.accepted_at.isoformat()

        asset_token = self.asset_token

        asset_urls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.asset_urls, Unset):
            asset_urls = self.asset_urls.to_dict()

        effective_from: str | Unset = UNSET
        if not isinstance(self.effective_from, Unset):
            effective_from = self.effective_from.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if asset_token is not UNSET:
            field_dict["asset_token"] = asset_token
        if asset_urls is not UNSET:
            field_dict["asset_urls"] = asset_urls
        if effective_from is not UNSET:
            field_dict["effective_from"] = effective_from

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_document_asset_ur_ls import PolicyDocumentAssetURLs

        d = dict(src_dict)
        _accepted_at = d.pop("accepted_at", UNSET)
        accepted_at: datetime.datetime | Unset
        if isinstance(_accepted_at, Unset):
            accepted_at = UNSET
        else:
            accepted_at = datetime.datetime.fromisoformat(_accepted_at)

        asset_token = d.pop("asset_token", UNSET)

        _asset_urls = d.pop("asset_urls", UNSET)
        asset_urls: PolicyDocumentAssetURLs | Unset
        if isinstance(_asset_urls, Unset):
            asset_urls = UNSET
        else:
            asset_urls = PolicyDocumentAssetURLs.from_dict(_asset_urls)

        _effective_from = d.pop("effective_from", UNSET)
        effective_from: datetime.datetime | Unset
        if isinstance(_effective_from, Unset):
            effective_from = UNSET
        else:
            effective_from = datetime.datetime.fromisoformat(_effective_from)

        account_document_response = cls(
            accepted_at=accepted_at,
            asset_token=asset_token,
            asset_urls=asset_urls,
            effective_from=effective_from,
        )

        account_document_response.additional_properties = d
        return account_document_response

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
