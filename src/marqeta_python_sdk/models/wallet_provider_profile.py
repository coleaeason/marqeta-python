from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account import Account
    from ..models.risk_assessment import RiskAssessment


T = TypeVar("T", bound="WalletProviderProfile")


@_attrs_define
class WalletProviderProfile:
    """Contains information held and provided by the digital wallet provider.

    Attributes:
        account (Account | Unset): Contains information related to the cardholder and provided by the digital wallet
            provider.
        device_score (str | Unset): Score from the device.
        pan_source (str | Unset): Source from which the digital wallet provider obtained the card primary account number
            (PAN).
        reason_code (str | Unset): Reason for the wallet provider's provisioning decision.

            * *01* – Cardholder's wallet account is too new relative to launch.
            * *02* – Cardholder's wallet account is too new relative to provisioning request.
            * *03* – Cardholder's wallet account/card pair is newer than date threshold.
            * *04* – Changes made to account data within the account threshold.
            * *05* – Suspicious transactions linked to this account.
            * *06* – Account has not had activity in the last year.
            * *07* – Suspended cards in the secure element.
            * *08* – Device was put in lost mode in the last seven days for longer than the duration threshold.
            * *09* – The number of provisioning attempts on this device in 24 hours exceeds threshold.
            * *0A* – There have been more than the threshold number of different cards attempted at provisioning to this
            phone in 24 hours.
            * *0B* – The card provisioning attempt contains a distinct name in excess of the threshold.
            * *0C* – The device score is less than 3.
            * *0D* – The account score is less than 4.
            * *0E* – Device provisioning location outside of the cardholder's wallet account home country.
            * *0G* – Suspect fraud.
        recommendation_reasons (list[str] | Unset): Array of recommendation reasons from the digital wallet provider.
        risk_assessment (RiskAssessment | Unset): Contains the digital wallet provider's risk assessment for
            provisioning the digital wallet token.
    """

    account: Account | Unset = UNSET
    device_score: str | Unset = UNSET
    pan_source: str | Unset = UNSET
    reason_code: str | Unset = UNSET
    recommendation_reasons: list[str] | Unset = UNSET
    risk_assessment: RiskAssessment | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        device_score = self.device_score

        pan_source = self.pan_source

        reason_code = self.reason_code

        recommendation_reasons: list[str] | Unset = UNSET
        if not isinstance(self.recommendation_reasons, Unset):
            recommendation_reasons = self.recommendation_reasons

        risk_assessment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.risk_assessment, Unset):
            risk_assessment = self.risk_assessment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account is not UNSET:
            field_dict["account"] = account
        if device_score is not UNSET:
            field_dict["device_score"] = device_score
        if pan_source is not UNSET:
            field_dict["pan_source"] = pan_source
        if reason_code is not UNSET:
            field_dict["reason_code"] = reason_code
        if recommendation_reasons is not UNSET:
            field_dict["recommendation_reasons"] = recommendation_reasons
        if risk_assessment is not UNSET:
            field_dict["risk_assessment"] = risk_assessment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account import Account
        from ..models.risk_assessment import RiskAssessment

        d = dict(src_dict)
        _account = d.pop("account", UNSET)
        account: Account | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = Account.from_dict(_account)

        device_score = d.pop("device_score", UNSET)

        pan_source = d.pop("pan_source", UNSET)

        reason_code = d.pop("reason_code", UNSET)

        recommendation_reasons = cast(list[str], d.pop("recommendation_reasons", UNSET))

        _risk_assessment = d.pop("risk_assessment", UNSET)
        risk_assessment: RiskAssessment | Unset
        if isinstance(_risk_assessment, Unset):
            risk_assessment = UNSET
        else:
            risk_assessment = RiskAssessment.from_dict(_risk_assessment)

        wallet_provider_profile = cls(
            account=account,
            device_score=device_score,
            pan_source=pan_source,
            reason_code=reason_code,
            recommendation_reasons=recommendation_reasons,
            risk_assessment=risk_assessment,
        )

        wallet_provider_profile.additional_properties = d
        return wallet_provider_profile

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
