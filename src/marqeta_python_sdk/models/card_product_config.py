from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_life_cycle import CardLifeCycle
    from ..models.card_product_fulfillment import CardProductFulfillment
    from ..models.clearing_and_settlement import ClearingAndSettlement
    from ..models.digital_wallet_tokenization import DigitalWalletTokenization
    from ..models.jit_funding import JitFunding
    from ..models.poi import Poi
    from ..models.selective_auth import SelectiveAuth
    from ..models.special import Special
    from ..models.transaction_controls import TransactionControls


T = TypeVar("T", bound="CardProductConfig")


@_attrs_define
class CardProductConfig:
    """
    Attributes:
        card_life_cycle (CardLifeCycle | Unset):
        clearing_and_settlement (ClearingAndSettlement | Unset):
        digital_wallet_tokenization (DigitalWalletTokenization | Unset):
        fulfillment (CardProductFulfillment | Unset):
        jit_funding (JitFunding | Unset):
        poi (Poi | Unset):
        selective_auth (SelectiveAuth | Unset):
        special (Special | Unset):
        transaction_controls (TransactionControls | Unset):
    """

    card_life_cycle: CardLifeCycle | Unset = UNSET
    clearing_and_settlement: ClearingAndSettlement | Unset = UNSET
    digital_wallet_tokenization: DigitalWalletTokenization | Unset = UNSET
    fulfillment: CardProductFulfillment | Unset = UNSET
    jit_funding: JitFunding | Unset = UNSET
    poi: Poi | Unset = UNSET
    selective_auth: SelectiveAuth | Unset = UNSET
    special: Special | Unset = UNSET
    transaction_controls: TransactionControls | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_life_cycle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_life_cycle, Unset):
            card_life_cycle = self.card_life_cycle.to_dict()

        clearing_and_settlement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.clearing_and_settlement, Unset):
            clearing_and_settlement = self.clearing_and_settlement.to_dict()

        digital_wallet_tokenization: dict[str, Any] | Unset = UNSET
        if not isinstance(self.digital_wallet_tokenization, Unset):
            digital_wallet_tokenization = self.digital_wallet_tokenization.to_dict()

        fulfillment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fulfillment, Unset):
            fulfillment = self.fulfillment.to_dict()

        jit_funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jit_funding, Unset):
            jit_funding = self.jit_funding.to_dict()

        poi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.poi, Unset):
            poi = self.poi.to_dict()

        selective_auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.selective_auth, Unset):
            selective_auth = self.selective_auth.to_dict()

        special: dict[str, Any] | Unset = UNSET
        if not isinstance(self.special, Unset):
            special = self.special.to_dict()

        transaction_controls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_controls, Unset):
            transaction_controls = self.transaction_controls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_life_cycle is not UNSET:
            field_dict["card_life_cycle"] = card_life_cycle
        if clearing_and_settlement is not UNSET:
            field_dict["clearing_and_settlement"] = clearing_and_settlement
        if digital_wallet_tokenization is not UNSET:
            field_dict["digital_wallet_tokenization"] = digital_wallet_tokenization
        if fulfillment is not UNSET:
            field_dict["fulfillment"] = fulfillment
        if jit_funding is not UNSET:
            field_dict["jit_funding"] = jit_funding
        if poi is not UNSET:
            field_dict["poi"] = poi
        if selective_auth is not UNSET:
            field_dict["selective_auth"] = selective_auth
        if special is not UNSET:
            field_dict["special"] = special
        if transaction_controls is not UNSET:
            field_dict["transaction_controls"] = transaction_controls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_life_cycle import CardLifeCycle
        from ..models.card_product_fulfillment import CardProductFulfillment
        from ..models.clearing_and_settlement import ClearingAndSettlement
        from ..models.digital_wallet_tokenization import DigitalWalletTokenization
        from ..models.jit_funding import JitFunding
        from ..models.poi import Poi
        from ..models.selective_auth import SelectiveAuth
        from ..models.special import Special
        from ..models.transaction_controls import TransactionControls

        d = dict(src_dict)
        _card_life_cycle = d.pop("card_life_cycle", UNSET)
        card_life_cycle: CardLifeCycle | Unset
        if isinstance(_card_life_cycle, Unset):
            card_life_cycle = UNSET
        else:
            card_life_cycle = CardLifeCycle.from_dict(_card_life_cycle)

        _clearing_and_settlement = d.pop("clearing_and_settlement", UNSET)
        clearing_and_settlement: ClearingAndSettlement | Unset
        if isinstance(_clearing_and_settlement, Unset):
            clearing_and_settlement = UNSET
        else:
            clearing_and_settlement = ClearingAndSettlement.from_dict(_clearing_and_settlement)

        _digital_wallet_tokenization = d.pop("digital_wallet_tokenization", UNSET)
        digital_wallet_tokenization: DigitalWalletTokenization | Unset
        if isinstance(_digital_wallet_tokenization, Unset):
            digital_wallet_tokenization = UNSET
        else:
            digital_wallet_tokenization = DigitalWalletTokenization.from_dict(_digital_wallet_tokenization)

        _fulfillment = d.pop("fulfillment", UNSET)
        fulfillment: CardProductFulfillment | Unset
        if isinstance(_fulfillment, Unset):
            fulfillment = UNSET
        else:
            fulfillment = CardProductFulfillment.from_dict(_fulfillment)

        _jit_funding = d.pop("jit_funding", UNSET)
        jit_funding: JitFunding | Unset
        if isinstance(_jit_funding, Unset):
            jit_funding = UNSET
        else:
            jit_funding = JitFunding.from_dict(_jit_funding)

        _poi = d.pop("poi", UNSET)
        poi: Poi | Unset
        if isinstance(_poi, Unset):
            poi = UNSET
        else:
            poi = Poi.from_dict(_poi)

        _selective_auth = d.pop("selective_auth", UNSET)
        selective_auth: SelectiveAuth | Unset
        if isinstance(_selective_auth, Unset):
            selective_auth = UNSET
        else:
            selective_auth = SelectiveAuth.from_dict(_selective_auth)

        _special = d.pop("special", UNSET)
        special: Special | Unset
        if isinstance(_special, Unset):
            special = UNSET
        else:
            special = Special.from_dict(_special)

        _transaction_controls = d.pop("transaction_controls", UNSET)
        transaction_controls: TransactionControls | Unset
        if isinstance(_transaction_controls, Unset):
            transaction_controls = UNSET
        else:
            transaction_controls = TransactionControls.from_dict(_transaction_controls)

        card_product_config = cls(
            card_life_cycle=card_life_cycle,
            clearing_and_settlement=clearing_and_settlement,
            digital_wallet_tokenization=digital_wallet_tokenization,
            fulfillment=fulfillment,
            jit_funding=jit_funding,
            poi=poi,
            selective_auth=selective_auth,
            special=special,
            transaction_controls=transaction_controls,
        )

        card_product_config.additional_properties = d
        return card_product_config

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
