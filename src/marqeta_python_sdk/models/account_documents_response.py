from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_document_response import AccountDocumentResponse


T = TypeVar("T", bound="AccountDocumentsResponse")


@_attrs_define
class AccountDocumentsResponse:
    """Account documents response.

    Attributes:
        account_statement (AccountDocumentResponse | Unset): Account document response.
        benefits_disclosure (AccountDocumentResponse | Unset): Account document response.
        card_member_agreement (AccountDocumentResponse | Unset): Account document response.
        e_disclosure (AccountDocumentResponse | Unset): Account document response.
        privacy_policy (AccountDocumentResponse | Unset): Account document response.
        rewards_disclosure (AccountDocumentResponse | Unset): Account document response.
        summary_of_credit_terms (AccountDocumentResponse | Unset): Account document response.
        terms_schedule (AccountDocumentResponse | Unset): Account document response.
    """

    account_statement: AccountDocumentResponse | Unset = UNSET
    benefits_disclosure: AccountDocumentResponse | Unset = UNSET
    card_member_agreement: AccountDocumentResponse | Unset = UNSET
    e_disclosure: AccountDocumentResponse | Unset = UNSET
    privacy_policy: AccountDocumentResponse | Unset = UNSET
    rewards_disclosure: AccountDocumentResponse | Unset = UNSET
    summary_of_credit_terms: AccountDocumentResponse | Unset = UNSET
    terms_schedule: AccountDocumentResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_statement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_statement, Unset):
            account_statement = self.account_statement.to_dict()

        benefits_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benefits_disclosure, Unset):
            benefits_disclosure = self.benefits_disclosure.to_dict()

        card_member_agreement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_member_agreement, Unset):
            card_member_agreement = self.card_member_agreement.to_dict()

        e_disclosure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_disclosure, Unset):
            e_disclosure = self.e_disclosure.to_dict()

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_statement is not UNSET:
            field_dict["account_statement"] = account_statement
        if benefits_disclosure is not UNSET:
            field_dict["benefits_disclosure"] = benefits_disclosure
        if card_member_agreement is not UNSET:
            field_dict["card_member_agreement"] = card_member_agreement
        if e_disclosure is not UNSET:
            field_dict["e_disclosure"] = e_disclosure
        if privacy_policy is not UNSET:
            field_dict["privacy_policy"] = privacy_policy
        if rewards_disclosure is not UNSET:
            field_dict["rewards_disclosure"] = rewards_disclosure
        if summary_of_credit_terms is not UNSET:
            field_dict["summary_of_credit_terms"] = summary_of_credit_terms
        if terms_schedule is not UNSET:
            field_dict["terms_schedule"] = terms_schedule

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_document_response import AccountDocumentResponse

        d = dict(src_dict)
        _account_statement = d.pop("account_statement", UNSET)
        account_statement: AccountDocumentResponse | Unset
        if isinstance(_account_statement, Unset):
            account_statement = UNSET
        else:
            account_statement = AccountDocumentResponse.from_dict(_account_statement)

        _benefits_disclosure = d.pop("benefits_disclosure", UNSET)
        benefits_disclosure: AccountDocumentResponse | Unset
        if isinstance(_benefits_disclosure, Unset):
            benefits_disclosure = UNSET
        else:
            benefits_disclosure = AccountDocumentResponse.from_dict(_benefits_disclosure)

        _card_member_agreement = d.pop("card_member_agreement", UNSET)
        card_member_agreement: AccountDocumentResponse | Unset
        if isinstance(_card_member_agreement, Unset):
            card_member_agreement = UNSET
        else:
            card_member_agreement = AccountDocumentResponse.from_dict(_card_member_agreement)

        _e_disclosure = d.pop("e_disclosure", UNSET)
        e_disclosure: AccountDocumentResponse | Unset
        if isinstance(_e_disclosure, Unset):
            e_disclosure = UNSET
        else:
            e_disclosure = AccountDocumentResponse.from_dict(_e_disclosure)

        _privacy_policy = d.pop("privacy_policy", UNSET)
        privacy_policy: AccountDocumentResponse | Unset
        if isinstance(_privacy_policy, Unset):
            privacy_policy = UNSET
        else:
            privacy_policy = AccountDocumentResponse.from_dict(_privacy_policy)

        _rewards_disclosure = d.pop("rewards_disclosure", UNSET)
        rewards_disclosure: AccountDocumentResponse | Unset
        if isinstance(_rewards_disclosure, Unset):
            rewards_disclosure = UNSET
        else:
            rewards_disclosure = AccountDocumentResponse.from_dict(_rewards_disclosure)

        _summary_of_credit_terms = d.pop("summary_of_credit_terms", UNSET)
        summary_of_credit_terms: AccountDocumentResponse | Unset
        if isinstance(_summary_of_credit_terms, Unset):
            summary_of_credit_terms = UNSET
        else:
            summary_of_credit_terms = AccountDocumentResponse.from_dict(_summary_of_credit_terms)

        _terms_schedule = d.pop("terms_schedule", UNSET)
        terms_schedule: AccountDocumentResponse | Unset
        if isinstance(_terms_schedule, Unset):
            terms_schedule = UNSET
        else:
            terms_schedule = AccountDocumentResponse.from_dict(_terms_schedule)

        account_documents_response = cls(
            account_statement=account_statement,
            benefits_disclosure=benefits_disclosure,
            card_member_agreement=card_member_agreement,
            e_disclosure=e_disclosure,
            privacy_policy=privacy_policy,
            rewards_disclosure=rewards_disclosure,
            summary_of_credit_terms=summary_of_credit_terms,
            terms_schedule=terms_schedule,
        )

        account_documents_response.additional_properties = d
        return account_documents_response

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
