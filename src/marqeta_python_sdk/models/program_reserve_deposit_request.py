from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProgramReserveDepositRequest")


@_attrs_define
class ProgramReserveDepositRequest:
    """
    Attributes:
        amount (float): Amount of the deposit.
        currency_code (str): Three-digit ISO 4217 currency code.
        token (str): Unique identifier of the deposit request.
        idempotent_hash (str | Unset): Idempotent hash value associated with the deposit request.
        is_collateral (bool | Unset):
        memo (str | Unset): Memo or note describing the deposit request.
        tags (str | Unset): Comma-delimited list of tags describing the deposit request.
    """

    amount: float
    currency_code: str
    token: str
    idempotent_hash: str | Unset = UNSET
    is_collateral: bool | Unset = UNSET
    memo: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency_code = self.currency_code

        token = self.token

        idempotent_hash = self.idempotent_hash

        is_collateral = self.is_collateral

        memo = self.memo

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency_code": currency_code,
                "token": token,
            }
        )
        if idempotent_hash is not UNSET:
            field_dict["idempotentHash"] = idempotent_hash
        if is_collateral is not UNSET:
            field_dict["is_collateral"] = is_collateral
        if memo is not UNSET:
            field_dict["memo"] = memo
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency_code = d.pop("currency_code")

        token = d.pop("token")

        idempotent_hash = d.pop("idempotentHash", UNSET)

        is_collateral = d.pop("is_collateral", UNSET)

        memo = d.pop("memo", UNSET)

        tags = d.pop("tags", UNSET)

        program_reserve_deposit_request = cls(
            amount=amount,
            currency_code=currency_code,
            token=token,
            idempotent_hash=idempotent_hash,
            is_collateral=is_collateral,
            memo=memo,
            tags=tags,
        )

        program_reserve_deposit_request.additional_properties = d
        return program_reserve_deposit_request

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
