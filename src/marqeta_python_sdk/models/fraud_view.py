from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.issuer_fraud_view import IssuerFraudView
    from ..models.network_account_intelligence_score import NetworkAccountIntelligenceScore
    from ..models.network_fraud_view import NetworkFraudView


T = TypeVar("T", bound="FraudView")


@_attrs_define
class FraudView:
    """Contains one or more fraud determinations by the card network that apply to either the transaction or the
    cardholder's account.

        Attributes:
            issuer_processor (IssuerFraudView | Unset): Contains one or more fraud determinations by the card network that
                apply to either the transaction or the cardholder's account.
            network (NetworkFraudView | Unset): Contains network-provided information about fraud determinations.
            network_account_intelligence_score (NetworkAccountIntelligenceScore | Unset): Account intelligence score
                information, as provided by the Mastercard network.
    """

    issuer_processor: IssuerFraudView | Unset = UNSET
    network: NetworkFraudView | Unset = UNSET
    network_account_intelligence_score: NetworkAccountIntelligenceScore | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        issuer_processor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.issuer_processor, Unset):
            issuer_processor = self.issuer_processor.to_dict()

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        network_account_intelligence_score: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_account_intelligence_score, Unset):
            network_account_intelligence_score = self.network_account_intelligence_score.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if issuer_processor is not UNSET:
            field_dict["issuer_processor"] = issuer_processor
        if network is not UNSET:
            field_dict["network"] = network
        if network_account_intelligence_score is not UNSET:
            field_dict["network_account_intelligence_score"] = network_account_intelligence_score

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.issuer_fraud_view import IssuerFraudView
        from ..models.network_account_intelligence_score import NetworkAccountIntelligenceScore
        from ..models.network_fraud_view import NetworkFraudView

        d = dict(src_dict)
        _issuer_processor = d.pop("issuer_processor", UNSET)
        issuer_processor: IssuerFraudView | Unset
        if isinstance(_issuer_processor, Unset):
            issuer_processor = UNSET
        else:
            issuer_processor = IssuerFraudView.from_dict(_issuer_processor)

        _network = d.pop("network", UNSET)
        network: NetworkFraudView | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = NetworkFraudView.from_dict(_network)

        _network_account_intelligence_score = d.pop("network_account_intelligence_score", UNSET)
        network_account_intelligence_score: NetworkAccountIntelligenceScore | Unset
        if isinstance(_network_account_intelligence_score, Unset):
            network_account_intelligence_score = UNSET
        else:
            network_account_intelligence_score = NetworkAccountIntelligenceScore.from_dict(
                _network_account_intelligence_score
            )

        fraud_view = cls(
            issuer_processor=issuer_processor,
            network=network,
            network_account_intelligence_score=network_account_intelligence_score,
        )

        fraud_view.additional_properties = d
        return fraud_view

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
