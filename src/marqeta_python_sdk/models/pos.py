from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pos_card_data_input_capability import PosCardDataInputCapability
from ..models.pos_cardholder_authentication_method import PosCardholderAuthenticationMethod
from ..models.pos_pan_entry_mode import PosPanEntryMode
from ..models.pos_pin_entry_mode import PosPinEntryMode
from ..models.pos_special_condition_indicator import PosSpecialConditionIndicator
from ..models.pos_terminal_attendance import PosTerminalAttendance
from ..models.pos_terminal_location import PosTerminalLocation
from ..models.pos_terminal_type import PosTerminalType
from ..models.pos_transaction_initiated_by import PosTransactionInitiatedBy
from ..models.pos_transaction_initiated_category import PosTransactionInitiatedCategory
from ..types import UNSET, Unset

T = TypeVar("T", bound="Pos")


@_attrs_define
class Pos:
    """Contains information about the point of sale, including details on how the card was presented.

    Returned if provided by the card network, and the request uses Transaction Model v2 of the Marqeta Core API.
    Not returned for Transaction Model v1 requests.

        Attributes:
            card_data_input_capability (PosCardDataInputCapability | Unset): How the terminal accepts card data.
            card_holder_presence (bool | Unset): Whether the cardholder was present during the transaction. Default: False.
            card_presence (bool | Unset): Whether the card was present during the transaction. Default: False.
            cardholder_authentication_method (PosCardholderAuthenticationMethod | Unset): Method used to authenticate the
                cardholder.
            country_code (str | Unset): Country code of the card acceptor or terminal.
            county (str | Unset): County of the card acceptor or terminal.
            is_installment (bool | Unset): Whether the transaction is an installment payment. Default: False.
            is_recurring (bool | Unset): Whether the transaction is recurring. Default: False.
            pan_entry_mode (PosPanEntryMode | Unset): Method used for capturing the card primary account number (PAN) during
                the transaction.
            partial_approval_capable (bool | Unset): Indicates whether the card acceptor or terminal supports partial-
                approval transactions. Default: False.
            pin_entry_mode (PosPinEntryMode | Unset): Indicates whether the card acceptor or terminal can capture card
                personal identification numbers (PINs).

                *NOTE:* This field does not indicate whether a PIN was entered.
            pin_present (bool | Unset): Indicates whether the cardholder entered a PIN during the transaction. Default:
                False.
            purchase_amount_only (bool | Unset): Indicates whether the card acceptor or terminal supports purchase-only
                approvals. Default: False.
            special_condition_indicator (PosSpecialConditionIndicator | Unset): Indicates a higher-risk operation, such as a
                quasi-cash or cryptocurrency transaction.

                These transactions typically involve non-financial institutions.
            state (str | Unset): State, province, or territory of the card acceptor or terminal.
            terminal_attendance (PosTerminalAttendance | Unset): Whether the card acceptor/terminal was attended.
            terminal_id (str | Unset): Card acceptor or terminal identification number.
            terminal_location (PosTerminalLocation | Unset): Location of the card acceptor/terminal.
            terminal_type (PosTerminalType | Unset): Type of card acceptor/terminal.
            transaction_initiated_by (PosTransactionInitiatedBy | Unset): Specifies the initiator of the transaction.
            transaction_initiated_category (PosTransactionInitiatedCategory | Unset): Specifies the category of a point-of-
                sale transaction.
            zip_ (str | Unset): United States ZIP code of the card acceptor or terminal.
    """

    card_data_input_capability: PosCardDataInputCapability | Unset = UNSET
    card_holder_presence: bool | Unset = False
    card_presence: bool | Unset = False
    cardholder_authentication_method: PosCardholderAuthenticationMethod | Unset = UNSET
    country_code: str | Unset = UNSET
    county: str | Unset = UNSET
    is_installment: bool | Unset = False
    is_recurring: bool | Unset = False
    pan_entry_mode: PosPanEntryMode | Unset = UNSET
    partial_approval_capable: bool | Unset = False
    pin_entry_mode: PosPinEntryMode | Unset = UNSET
    pin_present: bool | Unset = False
    purchase_amount_only: bool | Unset = False
    special_condition_indicator: PosSpecialConditionIndicator | Unset = UNSET
    state: str | Unset = UNSET
    terminal_attendance: PosTerminalAttendance | Unset = UNSET
    terminal_id: str | Unset = UNSET
    terminal_location: PosTerminalLocation | Unset = UNSET
    terminal_type: PosTerminalType | Unset = UNSET
    transaction_initiated_by: PosTransactionInitiatedBy | Unset = UNSET
    transaction_initiated_category: PosTransactionInitiatedCategory | Unset = UNSET
    zip_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_data_input_capability: str | Unset = UNSET
        if not isinstance(self.card_data_input_capability, Unset):
            card_data_input_capability = self.card_data_input_capability.value

        card_holder_presence = self.card_holder_presence

        card_presence = self.card_presence

        cardholder_authentication_method: str | Unset = UNSET
        if not isinstance(self.cardholder_authentication_method, Unset):
            cardholder_authentication_method = self.cardholder_authentication_method.value

        country_code = self.country_code

        county = self.county

        is_installment = self.is_installment

        is_recurring = self.is_recurring

        pan_entry_mode: str | Unset = UNSET
        if not isinstance(self.pan_entry_mode, Unset):
            pan_entry_mode = self.pan_entry_mode.value

        partial_approval_capable = self.partial_approval_capable

        pin_entry_mode: str | Unset = UNSET
        if not isinstance(self.pin_entry_mode, Unset):
            pin_entry_mode = self.pin_entry_mode.value

        pin_present = self.pin_present

        purchase_amount_only = self.purchase_amount_only

        special_condition_indicator: str | Unset = UNSET
        if not isinstance(self.special_condition_indicator, Unset):
            special_condition_indicator = self.special_condition_indicator.value

        state = self.state

        terminal_attendance: str | Unset = UNSET
        if not isinstance(self.terminal_attendance, Unset):
            terminal_attendance = self.terminal_attendance.value

        terminal_id = self.terminal_id

        terminal_location: str | Unset = UNSET
        if not isinstance(self.terminal_location, Unset):
            terminal_location = self.terminal_location.value

        terminal_type: str | Unset = UNSET
        if not isinstance(self.terminal_type, Unset):
            terminal_type = self.terminal_type.value

        transaction_initiated_by: str | Unset = UNSET
        if not isinstance(self.transaction_initiated_by, Unset):
            transaction_initiated_by = self.transaction_initiated_by.value

        transaction_initiated_category: str | Unset = UNSET
        if not isinstance(self.transaction_initiated_category, Unset):
            transaction_initiated_category = self.transaction_initiated_category.value

        zip_ = self.zip_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if card_data_input_capability is not UNSET:
            field_dict["card_data_input_capability"] = card_data_input_capability
        if card_holder_presence is not UNSET:
            field_dict["card_holder_presence"] = card_holder_presence
        if card_presence is not UNSET:
            field_dict["card_presence"] = card_presence
        if cardholder_authentication_method is not UNSET:
            field_dict["cardholder_authentication_method"] = cardholder_authentication_method
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if county is not UNSET:
            field_dict["county"] = county
        if is_installment is not UNSET:
            field_dict["is_installment"] = is_installment
        if is_recurring is not UNSET:
            field_dict["is_recurring"] = is_recurring
        if pan_entry_mode is not UNSET:
            field_dict["pan_entry_mode"] = pan_entry_mode
        if partial_approval_capable is not UNSET:
            field_dict["partial_approval_capable"] = partial_approval_capable
        if pin_entry_mode is not UNSET:
            field_dict["pin_entry_mode"] = pin_entry_mode
        if pin_present is not UNSET:
            field_dict["pin_present"] = pin_present
        if purchase_amount_only is not UNSET:
            field_dict["purchase_amount_only"] = purchase_amount_only
        if special_condition_indicator is not UNSET:
            field_dict["special_condition_indicator"] = special_condition_indicator
        if state is not UNSET:
            field_dict["state"] = state
        if terminal_attendance is not UNSET:
            field_dict["terminal_attendance"] = terminal_attendance
        if terminal_id is not UNSET:
            field_dict["terminal_id"] = terminal_id
        if terminal_location is not UNSET:
            field_dict["terminal_location"] = terminal_location
        if terminal_type is not UNSET:
            field_dict["terminal_type"] = terminal_type
        if transaction_initiated_by is not UNSET:
            field_dict["transaction_initiated_by"] = transaction_initiated_by
        if transaction_initiated_category is not UNSET:
            field_dict["transaction_initiated_category"] = transaction_initiated_category
        if zip_ is not UNSET:
            field_dict["zip"] = zip_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _card_data_input_capability = d.pop("card_data_input_capability", UNSET)
        card_data_input_capability: PosCardDataInputCapability | Unset
        if isinstance(_card_data_input_capability, Unset):
            card_data_input_capability = UNSET
        else:
            card_data_input_capability = PosCardDataInputCapability(_card_data_input_capability)

        card_holder_presence = d.pop("card_holder_presence", UNSET)

        card_presence = d.pop("card_presence", UNSET)

        _cardholder_authentication_method = d.pop("cardholder_authentication_method", UNSET)
        cardholder_authentication_method: PosCardholderAuthenticationMethod | Unset
        if isinstance(_cardholder_authentication_method, Unset):
            cardholder_authentication_method = UNSET
        else:
            cardholder_authentication_method = PosCardholderAuthenticationMethod(_cardholder_authentication_method)

        country_code = d.pop("country_code", UNSET)

        county = d.pop("county", UNSET)

        is_installment = d.pop("is_installment", UNSET)

        is_recurring = d.pop("is_recurring", UNSET)

        _pan_entry_mode = d.pop("pan_entry_mode", UNSET)
        pan_entry_mode: PosPanEntryMode | Unset
        if isinstance(_pan_entry_mode, Unset):
            pan_entry_mode = UNSET
        else:
            pan_entry_mode = PosPanEntryMode(_pan_entry_mode)

        partial_approval_capable = d.pop("partial_approval_capable", UNSET)

        _pin_entry_mode = d.pop("pin_entry_mode", UNSET)
        pin_entry_mode: PosPinEntryMode | Unset
        if isinstance(_pin_entry_mode, Unset):
            pin_entry_mode = UNSET
        else:
            pin_entry_mode = PosPinEntryMode(_pin_entry_mode)

        pin_present = d.pop("pin_present", UNSET)

        purchase_amount_only = d.pop("purchase_amount_only", UNSET)

        _special_condition_indicator = d.pop("special_condition_indicator", UNSET)
        special_condition_indicator: PosSpecialConditionIndicator | Unset
        if isinstance(_special_condition_indicator, Unset):
            special_condition_indicator = UNSET
        else:
            special_condition_indicator = PosSpecialConditionIndicator(_special_condition_indicator)

        state = d.pop("state", UNSET)

        _terminal_attendance = d.pop("terminal_attendance", UNSET)
        terminal_attendance: PosTerminalAttendance | Unset
        if isinstance(_terminal_attendance, Unset):
            terminal_attendance = UNSET
        else:
            terminal_attendance = PosTerminalAttendance(_terminal_attendance)

        terminal_id = d.pop("terminal_id", UNSET)

        _terminal_location = d.pop("terminal_location", UNSET)
        terminal_location: PosTerminalLocation | Unset
        if isinstance(_terminal_location, Unset):
            terminal_location = UNSET
        else:
            terminal_location = PosTerminalLocation(_terminal_location)

        _terminal_type = d.pop("terminal_type", UNSET)
        terminal_type: PosTerminalType | Unset
        if isinstance(_terminal_type, Unset):
            terminal_type = UNSET
        else:
            terminal_type = PosTerminalType(_terminal_type)

        _transaction_initiated_by = d.pop("transaction_initiated_by", UNSET)
        transaction_initiated_by: PosTransactionInitiatedBy | Unset
        if isinstance(_transaction_initiated_by, Unset):
            transaction_initiated_by = UNSET
        else:
            transaction_initiated_by = PosTransactionInitiatedBy(_transaction_initiated_by)

        _transaction_initiated_category = d.pop("transaction_initiated_category", UNSET)
        transaction_initiated_category: PosTransactionInitiatedCategory | Unset
        if isinstance(_transaction_initiated_category, Unset):
            transaction_initiated_category = UNSET
        else:
            transaction_initiated_category = PosTransactionInitiatedCategory(_transaction_initiated_category)

        zip_ = d.pop("zip", UNSET)

        pos = cls(
            card_data_input_capability=card_data_input_capability,
            card_holder_presence=card_holder_presence,
            card_presence=card_presence,
            cardholder_authentication_method=cardholder_authentication_method,
            country_code=country_code,
            county=county,
            is_installment=is_installment,
            is_recurring=is_recurring,
            pan_entry_mode=pan_entry_mode,
            partial_approval_capable=partial_approval_capable,
            pin_entry_mode=pin_entry_mode,
            pin_present=pin_present,
            purchase_amount_only=purchase_amount_only,
            special_condition_indicator=special_condition_indicator,
            state=state,
            terminal_attendance=terminal_attendance,
            terminal_id=terminal_id,
            terminal_location=terminal_location,
            terminal_type=terminal_type,
            transaction_initiated_by=transaction_initiated_by,
            transaction_initiated_category=transaction_initiated_category,
            zip_=zip_,
        )

        pos.additional_properties = d
        return pos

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
