from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_document_asset_and_template_req import PolicyDocumentAssetAndTemplateReq
    from ..models.policy_document_asset_req import PolicyDocumentAssetReq
    from ..models.policy_document_template_req import PolicyDocumentTemplateReq


T = TypeVar("T", bound="PolicyDocumentCreateReq")


@_attrs_define
class PolicyDocumentCreateReq:
    """Contains information on a document policy.

    Attributes:
        account_statement (PolicyDocumentTemplateReq): Request details for a template.
        benefits_disclosure_premium (PolicyDocumentAssetReq): Request details for a specific asset.
        benefits_disclosure_traditional (PolicyDocumentAssetReq): Request details for a specific asset.
        card_member_agreement (PolicyDocumentAssetReq): Request details for a specific asset.
        e_disclosure (PolicyDocumentAssetReq): Request details for a specific asset.
        name (str): Name of the document policy.
        noaa_multiple_reason_with_dodd_frank (PolicyDocumentTemplateReq): Request details for a template.
        noaa_single_reason (PolicyDocumentTemplateReq): Request details for a template.
        noaa_single_reason_with_dodd_frank (PolicyDocumentTemplateReq): Request details for a template.
        privacy_policy (PolicyDocumentAssetReq): Request details for a specific asset.
        summary_of_credit_terms (PolicyDocumentAssetAndTemplateReq): Request details for a specific asset and the
            template on which it was based.
        terms_schedule (PolicyDocumentTemplateReq): Request details for a template.
        pre_qualification_disclosure (PolicyDocumentAssetAndTemplateReq | Unset): Request details for a specific asset
            and the template on which it was based.
        rewards_disclosure (PolicyDocumentAssetAndTemplateReq | Unset): Request details for a specific asset and the
            template on which it was based.
        token (str | Unset): Unique identifier of the document policy.
    """

    account_statement: PolicyDocumentTemplateReq
    benefits_disclosure_premium: PolicyDocumentAssetReq
    benefits_disclosure_traditional: PolicyDocumentAssetReq
    card_member_agreement: PolicyDocumentAssetReq
    e_disclosure: PolicyDocumentAssetReq
    name: str
    noaa_multiple_reason_with_dodd_frank: PolicyDocumentTemplateReq
    noaa_single_reason: PolicyDocumentTemplateReq
    noaa_single_reason_with_dodd_frank: PolicyDocumentTemplateReq
    privacy_policy: PolicyDocumentAssetReq
    summary_of_credit_terms: PolicyDocumentAssetAndTemplateReq
    terms_schedule: PolicyDocumentTemplateReq
    pre_qualification_disclosure: PolicyDocumentAssetAndTemplateReq | Unset = UNSET
    rewards_disclosure: PolicyDocumentAssetAndTemplateReq | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_statement = self.account_statement.to_dict()

        benefits_disclosure_premium = self.benefits_disclosure_premium.to_dict()

        benefits_disclosure_traditional = self.benefits_disclosure_traditional.to_dict()

        card_member_agreement = self.card_member_agreement.to_dict()

        e_disclosure = self.e_disclosure.to_dict()

        name = self.name

        noaa_multiple_reason_with_dodd_frank = self.noaa_multiple_reason_with_dodd_frank.to_dict()

        noaa_single_reason = self.noaa_single_reason.to_dict()

        noaa_single_reason_with_dodd_frank = self.noaa_single_reason_with_dodd_frank.to_dict()

        privacy_policy = self.privacy_policy.to_dict()

        summary_of_credit_terms = self.summary_of_credit_terms.to_dict()

        terms_schedule = self.terms_schedule.to_dict()

        pre_qualification_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pre_qualification_disclosure, Unset):
            pre_qualification_disclosure = self.pre_qualification_disclosure.to_dict()

        rewards_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rewards_disclosure, Unset):
            rewards_disclosure = self.rewards_disclosure.to_dict()

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_statement": account_statement,
                "benefits_disclosure_premium": benefits_disclosure_premium,
                "benefits_disclosure_traditional": benefits_disclosure_traditional,
                "card_member_agreement": card_member_agreement,
                "e_disclosure": e_disclosure,
                "name": name,
                "noaa_multiple_reason_with_dodd_frank": noaa_multiple_reason_with_dodd_frank,
                "noaa_single_reason": noaa_single_reason,
                "noaa_single_reason_with_dodd_frank": noaa_single_reason_with_dodd_frank,
                "privacy_policy": privacy_policy,
                "summary_of_credit_terms": summary_of_credit_terms,
                "terms_schedule": terms_schedule,
            }
        )
        if pre_qualification_disclosure is not UNSET:
            field_dict["pre_qualification_disclosure"] = pre_qualification_disclosure
        if rewards_disclosure is not UNSET:
            field_dict["rewards_disclosure"] = rewards_disclosure
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_document_asset_and_template_req import PolicyDocumentAssetAndTemplateReq
        from ..models.policy_document_asset_req import PolicyDocumentAssetReq
        from ..models.policy_document_template_req import PolicyDocumentTemplateReq

        d = dict(src_dict)
        account_statement = PolicyDocumentTemplateReq.from_dict(d.pop("account_statement"))

        benefits_disclosure_premium = PolicyDocumentAssetReq.from_dict(d.pop("benefits_disclosure_premium"))

        benefits_disclosure_traditional = PolicyDocumentAssetReq.from_dict(d.pop("benefits_disclosure_traditional"))

        card_member_agreement = PolicyDocumentAssetReq.from_dict(d.pop("card_member_agreement"))

        e_disclosure = PolicyDocumentAssetReq.from_dict(d.pop("e_disclosure"))

        name = d.pop("name")

        noaa_multiple_reason_with_dodd_frank = PolicyDocumentTemplateReq.from_dict(
            d.pop("noaa_multiple_reason_with_dodd_frank")
        )

        noaa_single_reason = PolicyDocumentTemplateReq.from_dict(d.pop("noaa_single_reason"))

        noaa_single_reason_with_dodd_frank = PolicyDocumentTemplateReq.from_dict(
            d.pop("noaa_single_reason_with_dodd_frank")
        )

        privacy_policy = PolicyDocumentAssetReq.from_dict(d.pop("privacy_policy"))

        summary_of_credit_terms = PolicyDocumentAssetAndTemplateReq.from_dict(d.pop("summary_of_credit_terms"))

        terms_schedule = PolicyDocumentTemplateReq.from_dict(d.pop("terms_schedule"))

        _pre_qualification_disclosure = d.pop("pre_qualification_disclosure", UNSET)
        pre_qualification_disclosure: PolicyDocumentAssetAndTemplateReq | Unset
        if isinstance(_pre_qualification_disclosure, Unset):
            pre_qualification_disclosure = UNSET
        else:
            pre_qualification_disclosure = PolicyDocumentAssetAndTemplateReq.from_dict(_pre_qualification_disclosure)

        _rewards_disclosure = d.pop("rewards_disclosure", UNSET)
        rewards_disclosure: PolicyDocumentAssetAndTemplateReq | Unset
        if isinstance(_rewards_disclosure, Unset):
            rewards_disclosure = UNSET
        else:
            rewards_disclosure = PolicyDocumentAssetAndTemplateReq.from_dict(_rewards_disclosure)

        token = d.pop("token", UNSET)

        policy_document_create_req = cls(
            account_statement=account_statement,
            benefits_disclosure_premium=benefits_disclosure_premium,
            benefits_disclosure_traditional=benefits_disclosure_traditional,
            card_member_agreement=card_member_agreement,
            e_disclosure=e_disclosure,
            name=name,
            noaa_multiple_reason_with_dodd_frank=noaa_multiple_reason_with_dodd_frank,
            noaa_single_reason=noaa_single_reason,
            noaa_single_reason_with_dodd_frank=noaa_single_reason_with_dodd_frank,
            privacy_policy=privacy_policy,
            summary_of_credit_terms=summary_of_credit_terms,
            terms_schedule=terms_schedule,
            pre_qualification_disclosure=pre_qualification_disclosure,
            rewards_disclosure=rewards_disclosure,
            token=token,
        )

        policy_document_create_req.additional_properties = d
        return policy_document_create_req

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
