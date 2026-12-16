from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_document_asset_and_template_response import PolicyDocumentAssetAndTemplateResponse
    from ..models.policy_document_asset_response import PolicyDocumentAssetResponse
    from ..models.policy_document_template_response import PolicyDocumentTemplateResponse


T = TypeVar("T", bound="PolicyDocumentResponse")


@_attrs_define
class PolicyDocumentResponse:
    """Contains information on a document policy.

    Attributes:
        account_statement (PolicyDocumentTemplateResponse | Unset): Response details for a template.
        benefits_disclosure_premium (PolicyDocumentAssetResponse | Unset): Return details for a specific asset.
        benefits_disclosure_traditional (PolicyDocumentAssetResponse | Unset): Return details for a specific asset.
        card_member_agreement (PolicyDocumentAssetResponse | Unset): Return details for a specific asset.
        created_time (datetime.datetime | Unset): Date and time when the document policy was created on Marqeta's credit
            platform, in UTC.
        e_disclosure (PolicyDocumentAssetResponse | Unset): Return details for a specific asset.
        name (str | Unset): Name of the document policy.
        noaa_multiple_reason_with_dodd_frank (PolicyDocumentTemplateResponse | Unset): Response details for a template.
        noaa_single_reason (PolicyDocumentTemplateResponse | Unset): Response details for a template.
        noaa_single_reason_with_dodd_frank (PolicyDocumentTemplateResponse | Unset): Response details for a template.
        pre_qualification_disclosure (PolicyDocumentAssetAndTemplateResponse | Unset): Return details for a specific
            asset and the template on which it was based.
        privacy_policy (PolicyDocumentAssetResponse | Unset): Return details for a specific asset.
        rewards_disclosure (PolicyDocumentAssetAndTemplateResponse | Unset): Return details for a specific asset and the
            template on which it was based.
        summary_of_credit_terms (PolicyDocumentAssetAndTemplateResponse | Unset): Return details for a specific asset
            and the template on which it was based.
        terms_schedule (PolicyDocumentTemplateResponse | Unset): Response details for a template.
        token (str | Unset): Unique identifier of the document policy.
        updated_time (datetime.datetime | Unset): Date and time when the document policy was last updated on Marqeta's
            credit platform, in UTC.
    """

    account_statement: PolicyDocumentTemplateResponse | Unset = UNSET
    benefits_disclosure_premium: PolicyDocumentAssetResponse | Unset = UNSET
    benefits_disclosure_traditional: PolicyDocumentAssetResponse | Unset = UNSET
    card_member_agreement: PolicyDocumentAssetResponse | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    e_disclosure: PolicyDocumentAssetResponse | Unset = UNSET
    name: str | Unset = UNSET
    noaa_multiple_reason_with_dodd_frank: PolicyDocumentTemplateResponse | Unset = UNSET
    noaa_single_reason: PolicyDocumentTemplateResponse | Unset = UNSET
    noaa_single_reason_with_dodd_frank: PolicyDocumentTemplateResponse | Unset = UNSET
    pre_qualification_disclosure: PolicyDocumentAssetAndTemplateResponse | Unset = UNSET
    privacy_policy: PolicyDocumentAssetResponse | Unset = UNSET
    rewards_disclosure: PolicyDocumentAssetAndTemplateResponse | Unset = UNSET
    summary_of_credit_terms: PolicyDocumentAssetAndTemplateResponse | Unset = UNSET
    terms_schedule: PolicyDocumentTemplateResponse | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_statement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_statement, Unset):
            account_statement = self.account_statement.to_dict()

        benefits_disclosure_premium: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benefits_disclosure_premium, Unset):
            benefits_disclosure_premium = self.benefits_disclosure_premium.to_dict()

        benefits_disclosure_traditional: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benefits_disclosure_traditional, Unset):
            benefits_disclosure_traditional = self.benefits_disclosure_traditional.to_dict()

        card_member_agreement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_member_agreement, Unset):
            card_member_agreement = self.card_member_agreement.to_dict()

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        e_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_disclosure, Unset):
            e_disclosure = self.e_disclosure.to_dict()

        name = self.name

        noaa_multiple_reason_with_dodd_frank: dict[str, Any] | Unset = UNSET
        if not isinstance(self.noaa_multiple_reason_with_dodd_frank, Unset):
            noaa_multiple_reason_with_dodd_frank = self.noaa_multiple_reason_with_dodd_frank.to_dict()

        noaa_single_reason: dict[str, Any] | Unset = UNSET
        if not isinstance(self.noaa_single_reason, Unset):
            noaa_single_reason = self.noaa_single_reason.to_dict()

        noaa_single_reason_with_dodd_frank: dict[str, Any] | Unset = UNSET
        if not isinstance(self.noaa_single_reason_with_dodd_frank, Unset):
            noaa_single_reason_with_dodd_frank = self.noaa_single_reason_with_dodd_frank.to_dict()

        pre_qualification_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pre_qualification_disclosure, Unset):
            pre_qualification_disclosure = self.pre_qualification_disclosure.to_dict()

        privacy_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.privacy_policy, Unset):
            privacy_policy = self.privacy_policy.to_dict()

        rewards_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rewards_disclosure, Unset):
            rewards_disclosure = self.rewards_disclosure.to_dict()

        summary_of_credit_terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary_of_credit_terms, Unset):
            summary_of_credit_terms = self.summary_of_credit_terms.to_dict()

        terms_schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terms_schedule, Unset):
            terms_schedule = self.terms_schedule.to_dict()

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_statement is not UNSET:
            field_dict["account_statement"] = account_statement
        if benefits_disclosure_premium is not UNSET:
            field_dict["benefits_disclosure_premium"] = benefits_disclosure_premium
        if benefits_disclosure_traditional is not UNSET:
            field_dict["benefits_disclosure_traditional"] = benefits_disclosure_traditional
        if card_member_agreement is not UNSET:
            field_dict["card_member_agreement"] = card_member_agreement
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if e_disclosure is not UNSET:
            field_dict["e_disclosure"] = e_disclosure
        if name is not UNSET:
            field_dict["name"] = name
        if noaa_multiple_reason_with_dodd_frank is not UNSET:
            field_dict["noaa_multiple_reason_with_dodd_frank"] = noaa_multiple_reason_with_dodd_frank
        if noaa_single_reason is not UNSET:
            field_dict["noaa_single_reason"] = noaa_single_reason
        if noaa_single_reason_with_dodd_frank is not UNSET:
            field_dict["noaa_single_reason_with_dodd_frank"] = noaa_single_reason_with_dodd_frank
        if pre_qualification_disclosure is not UNSET:
            field_dict["pre_qualification_disclosure"] = pre_qualification_disclosure
        if privacy_policy is not UNSET:
            field_dict["privacy_policy"] = privacy_policy
        if rewards_disclosure is not UNSET:
            field_dict["rewards_disclosure"] = rewards_disclosure
        if summary_of_credit_terms is not UNSET:
            field_dict["summary_of_credit_terms"] = summary_of_credit_terms
        if terms_schedule is not UNSET:
            field_dict["terms_schedule"] = terms_schedule
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_document_asset_and_template_response import PolicyDocumentAssetAndTemplateResponse
        from ..models.policy_document_asset_response import PolicyDocumentAssetResponse
        from ..models.policy_document_template_response import PolicyDocumentTemplateResponse

        d = dict(src_dict)
        _account_statement = d.pop("account_statement", UNSET)
        account_statement: PolicyDocumentTemplateResponse | Unset
        if isinstance(_account_statement, Unset):
            account_statement = UNSET
        else:
            account_statement = PolicyDocumentTemplateResponse.from_dict(_account_statement)

        _benefits_disclosure_premium = d.pop("benefits_disclosure_premium", UNSET)
        benefits_disclosure_premium: PolicyDocumentAssetResponse | Unset
        if isinstance(_benefits_disclosure_premium, Unset):
            benefits_disclosure_premium = UNSET
        else:
            benefits_disclosure_premium = PolicyDocumentAssetResponse.from_dict(_benefits_disclosure_premium)

        _benefits_disclosure_traditional = d.pop("benefits_disclosure_traditional", UNSET)
        benefits_disclosure_traditional: PolicyDocumentAssetResponse | Unset
        if isinstance(_benefits_disclosure_traditional, Unset):
            benefits_disclosure_traditional = UNSET
        else:
            benefits_disclosure_traditional = PolicyDocumentAssetResponse.from_dict(_benefits_disclosure_traditional)

        _card_member_agreement = d.pop("card_member_agreement", UNSET)
        card_member_agreement: PolicyDocumentAssetResponse | Unset
        if isinstance(_card_member_agreement, Unset):
            card_member_agreement = UNSET
        else:
            card_member_agreement = PolicyDocumentAssetResponse.from_dict(_card_member_agreement)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _e_disclosure = d.pop("e_disclosure", UNSET)
        e_disclosure: PolicyDocumentAssetResponse | Unset
        if isinstance(_e_disclosure, Unset):
            e_disclosure = UNSET
        else:
            e_disclosure = PolicyDocumentAssetResponse.from_dict(_e_disclosure)

        name = d.pop("name", UNSET)

        _noaa_multiple_reason_with_dodd_frank = d.pop("noaa_multiple_reason_with_dodd_frank", UNSET)
        noaa_multiple_reason_with_dodd_frank: PolicyDocumentTemplateResponse | Unset
        if isinstance(_noaa_multiple_reason_with_dodd_frank, Unset):
            noaa_multiple_reason_with_dodd_frank = UNSET
        else:
            noaa_multiple_reason_with_dodd_frank = PolicyDocumentTemplateResponse.from_dict(
                _noaa_multiple_reason_with_dodd_frank
            )

        _noaa_single_reason = d.pop("noaa_single_reason", UNSET)
        noaa_single_reason: PolicyDocumentTemplateResponse | Unset
        if isinstance(_noaa_single_reason, Unset):
            noaa_single_reason = UNSET
        else:
            noaa_single_reason = PolicyDocumentTemplateResponse.from_dict(_noaa_single_reason)

        _noaa_single_reason_with_dodd_frank = d.pop("noaa_single_reason_with_dodd_frank", UNSET)
        noaa_single_reason_with_dodd_frank: PolicyDocumentTemplateResponse | Unset
        if isinstance(_noaa_single_reason_with_dodd_frank, Unset):
            noaa_single_reason_with_dodd_frank = UNSET
        else:
            noaa_single_reason_with_dodd_frank = PolicyDocumentTemplateResponse.from_dict(
                _noaa_single_reason_with_dodd_frank
            )

        _pre_qualification_disclosure = d.pop("pre_qualification_disclosure", UNSET)
        pre_qualification_disclosure: PolicyDocumentAssetAndTemplateResponse | Unset
        if isinstance(_pre_qualification_disclosure, Unset):
            pre_qualification_disclosure = UNSET
        else:
            pre_qualification_disclosure = PolicyDocumentAssetAndTemplateResponse.from_dict(
                _pre_qualification_disclosure
            )

        _privacy_policy = d.pop("privacy_policy", UNSET)
        privacy_policy: PolicyDocumentAssetResponse | Unset
        if isinstance(_privacy_policy, Unset):
            privacy_policy = UNSET
        else:
            privacy_policy = PolicyDocumentAssetResponse.from_dict(_privacy_policy)

        _rewards_disclosure = d.pop("rewards_disclosure", UNSET)
        rewards_disclosure: PolicyDocumentAssetAndTemplateResponse | Unset
        if isinstance(_rewards_disclosure, Unset):
            rewards_disclosure = UNSET
        else:
            rewards_disclosure = PolicyDocumentAssetAndTemplateResponse.from_dict(_rewards_disclosure)

        _summary_of_credit_terms = d.pop("summary_of_credit_terms", UNSET)
        summary_of_credit_terms: PolicyDocumentAssetAndTemplateResponse | Unset
        if isinstance(_summary_of_credit_terms, Unset):
            summary_of_credit_terms = UNSET
        else:
            summary_of_credit_terms = PolicyDocumentAssetAndTemplateResponse.from_dict(_summary_of_credit_terms)

        _terms_schedule = d.pop("terms_schedule", UNSET)
        terms_schedule: PolicyDocumentTemplateResponse | Unset
        if isinstance(_terms_schedule, Unset):
            terms_schedule = UNSET
        else:
            terms_schedule = PolicyDocumentTemplateResponse.from_dict(_terms_schedule)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        policy_document_response = cls(
            account_statement=account_statement,
            benefits_disclosure_premium=benefits_disclosure_premium,
            benefits_disclosure_traditional=benefits_disclosure_traditional,
            card_member_agreement=card_member_agreement,
            created_time=created_time,
            e_disclosure=e_disclosure,
            name=name,
            noaa_multiple_reason_with_dodd_frank=noaa_multiple_reason_with_dodd_frank,
            noaa_single_reason=noaa_single_reason,
            noaa_single_reason_with_dodd_frank=noaa_single_reason_with_dodd_frank,
            pre_qualification_disclosure=pre_qualification_disclosure,
            privacy_policy=privacy_policy,
            rewards_disclosure=rewards_disclosure,
            summary_of_credit_terms=summary_of_credit_terms,
            terms_schedule=terms_schedule,
            token=token,
            updated_time=updated_time,
        )

        policy_document_response.additional_properties = d
        return policy_document_response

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
