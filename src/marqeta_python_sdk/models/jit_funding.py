from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jit_funding_paymentcard_funding_source import JitFundingPaymentcardFundingSource
    from ..models.jit_funding_program_funding_source import JitFundingProgramFundingSource
    from ..models.jit_funding_programgateway_funding_source import JitFundingProgramgatewayFundingSource


T = TypeVar("T", bound="JitFunding")


@_attrs_define
class JitFunding:
    """
    Attributes:
        paymentcard_funding_source (JitFundingPaymentcardFundingSource | Unset):
        program_funding_source (JitFundingProgramFundingSource | Unset):
        programgateway_funding_source (JitFundingProgramgatewayFundingSource | Unset):
    """

    paymentcard_funding_source: JitFundingPaymentcardFundingSource | Unset = UNSET
    program_funding_source: JitFundingProgramFundingSource | Unset = UNSET
    programgateway_funding_source: JitFundingProgramgatewayFundingSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        paymentcard_funding_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paymentcard_funding_source, Unset):
            paymentcard_funding_source = self.paymentcard_funding_source.to_dict()

        program_funding_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.program_funding_source, Unset):
            program_funding_source = self.program_funding_source.to_dict()

        programgateway_funding_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.programgateway_funding_source, Unset):
            programgateway_funding_source = self.programgateway_funding_source.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if paymentcard_funding_source is not UNSET:
            field_dict["paymentcard_funding_source"] = paymentcard_funding_source
        if program_funding_source is not UNSET:
            field_dict["program_funding_source"] = program_funding_source
        if programgateway_funding_source is not UNSET:
            field_dict["programgateway_funding_source"] = programgateway_funding_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jit_funding_paymentcard_funding_source import JitFundingPaymentcardFundingSource
        from ..models.jit_funding_program_funding_source import JitFundingProgramFundingSource
        from ..models.jit_funding_programgateway_funding_source import JitFundingProgramgatewayFundingSource

        d = dict(src_dict)
        _paymentcard_funding_source = d.pop("paymentcard_funding_source", UNSET)
        paymentcard_funding_source: JitFundingPaymentcardFundingSource | Unset
        if isinstance(_paymentcard_funding_source, Unset):
            paymentcard_funding_source = UNSET
        else:
            paymentcard_funding_source = JitFundingPaymentcardFundingSource.from_dict(_paymentcard_funding_source)

        _program_funding_source = d.pop("program_funding_source", UNSET)
        program_funding_source: JitFundingProgramFundingSource | Unset
        if isinstance(_program_funding_source, Unset):
            program_funding_source = UNSET
        else:
            program_funding_source = JitFundingProgramFundingSource.from_dict(_program_funding_source)

        _programgateway_funding_source = d.pop("programgateway_funding_source", UNSET)
        programgateway_funding_source: JitFundingProgramgatewayFundingSource | Unset
        if isinstance(_programgateway_funding_source, Unset):
            programgateway_funding_source = UNSET
        else:
            programgateway_funding_source = JitFundingProgramgatewayFundingSource.from_dict(
                _programgateway_funding_source
            )

        jit_funding = cls(
            paymentcard_funding_source=paymentcard_funding_source,
            program_funding_source=program_funding_source,
            programgateway_funding_source=programgateway_funding_source,
        )

        jit_funding.additional_properties = d
        return jit_funding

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
