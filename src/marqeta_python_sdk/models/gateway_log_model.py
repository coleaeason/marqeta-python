from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_response import GatewayResponse


T = TypeVar("T", bound="GatewayLogModel")


@_attrs_define
class GatewayLogModel:
    """Contains information from the JIT Funding gateway in response to a funding request.

    Attributes:
        message (str): Message about the status of the funding request.
            Useful for determining whether it was approved and completed successfully, declined by the gateway, or timed
            out.
        order_number (str): Customer order number, same value as `transaction.token`.
        transaction_id (str): Customer-defined identifier for the transaction.
        duration (int | Unset): Length of time in milliseconds that the gateway took to respond to a funding request.
        response (GatewayResponse | Unset): Contains information from the gateway in response to a funding request.
        timed_out (bool | Unset): Whether the gateway sent a response (`true`) or timed out (`false`). Default: False.
    """

    message: str
    order_number: str
    transaction_id: str
    duration: int | Unset = UNSET
    response: GatewayResponse | Unset = UNSET
    timed_out: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        order_number = self.order_number

        transaction_id = self.transaction_id

        duration = self.duration

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        timed_out = self.timed_out

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "order_number": order_number,
                "transaction_id": transaction_id,
            }
        )
        if duration is not UNSET:
            field_dict["duration"] = duration
        if response is not UNSET:
            field_dict["response"] = response
        if timed_out is not UNSET:
            field_dict["timed_out"] = timed_out

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_response import GatewayResponse

        d = dict(src_dict)
        message = d.pop("message")

        order_number = d.pop("order_number")

        transaction_id = d.pop("transaction_id")

        duration = d.pop("duration", UNSET)

        _response = d.pop("response", UNSET)
        response: GatewayResponse | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = GatewayResponse.from_dict(_response)

        timed_out = d.pop("timed_out", UNSET)

        gateway_log_model = cls(
            message=message,
            order_number=order_number,
            transaction_id=transaction_id,
            duration=duration,
            response=response,
            timed_out=timed_out,
        )

        gateway_log_model.additional_properties = d
        return gateway_log_model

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
