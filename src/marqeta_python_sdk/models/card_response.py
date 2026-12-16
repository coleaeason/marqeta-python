from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_response_fulfillment_status import CardResponseFulfillmentStatus
from ..models.card_response_instrument_type import CardResponseInstrumentType
from ..models.card_response_state import CardResponseState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.activation_actions import ActivationActions
    from ..models.card_fulfillment_response import CardFulfillmentResponse
    from ..models.card_response_metadata import CardResponseMetadata
    from ..models.user_card_holder_response import UserCardHolderResponse


T = TypeVar("T", bound="CardResponse")


@_attrs_define
class CardResponse:
    """Contains information about the card used in the transaction.

    Attributes:
        barcode (str): Barcode printed on the card, expressed as numerals.
        card_product_token (str): Unique identifier of the card product.
        created_time (datetime.datetime): Date and time when the resource was created, in UTC.
        expiration (str): Expiration date in `MMyy` format.
        expiration_time (datetime.datetime): Expiration date and time, in UTC.
        fulfillment_status (CardResponseFulfillmentStatus): Card fulfillment status:

            * *ISSUED:* Initial state of all newly created/issued cards.
            * *ORDERED:* Card ordered through the card fulfillment provider.
            * *REORDERED:* Card reordered through the card fulfillment provider.
            * *REJECTED:* Card rejected by the card fulfillment provider.
            * *SHIPPED:* Card shipped by the card fulfillment provider.
            * *DELIVERED:* Card delivered by the card fulfillment provider.
            * *DIGITALLY_PRESENTED:* Card digitally presented using the `/cards/{token}/showpan` endpoint; does not affect
            the delivery of physical cards.
        last_four (str): Last four digits of the card primary account number (PAN).
        last_modified_time (datetime.datetime): Date and time when the resource was last modified, in UTC.
        pan (str): Primary account number (PAN) of the card.
        pin_is_set (bool): Specifies if the personal identification number (PIN) has been set for the card. Default:
            False.
        state (CardResponseState): Indicates the state of the card.
        state_reason (str): Descriptive reason for why the card is in its current state.
            For example, "Card activated by cardholder".
        token (str): Unique identifier of the card.
        user_token (str): Unique identifier of the cardholder.
        field_3csc (str | Unset):
        account_tokens (list[str] | Unset): List of account tokens associated with the card
        activation_actions (ActivationActions | Unset): Defines actions to execute when the card is activated.
            The fields in this object are mutually exclusive.
        bulk_issuance_token (str | Unset): Unique identifier of the bulk card order.
        chip_cvv_contactless_number (str | Unset):
        chip_cvv_number (str | Unset): Three-digit card verification value (ICVV) stored on the chip of the card.
        contactless_exemption_counter (int | Unset): Running count of the contactless transactions successfully
            completed since the last strong customer authentication (SCA) challenge was issued.
            You can limit the number of contactless transactions that can be performed without issuing an SCA challenge at
            the card product level.

            For more information about strong customer authentication, see <</core-api/card-products, Card Products>>.
        contactless_exemption_total_amount (float | Unset): Running total of the money spent in contactless transactions
            successfully completed since the last strong customer authentication (SCA) challenge was issued.
            You can limit the total amount that can be spent in contactless transactions without issuing an SCA challenge at
            the card product level.

            For more information about strong customer authentication, see <</core-api/card-products, Card Products>>.
        contactless_exemption_transaction_currency (str | Unset): Indicates the currency type of the transaction.
        cvv_number (str | Unset): Three-digit card verification value (CVV2 or CVC2) printed on the card.
        expedite (bool | Unset): A value of `true` indicates that you requested expedited processing of the card from
            your card fulfillment provider. Default: False.
        fulfillment (CardFulfillmentResponse | Unset): Determines physical characteristics of a card and shipment
            information.
        instrument_type (CardResponseInstrumentType | Unset): Instrument type of the card:

            * *PHYSICAL_MSR:* A physical card with a magnetic stripe. This is the default physical card type.
            * *PHYSICAL_ICC:* A physical card with an integrated circuit, or "chip."
            * *PHYSICAL_CONTACTLESS:* A physical card that uses radio frequency identification (RFID) or near-field
            communication (NFC) to enable payment over a secure radio interface.
            * *PHYSICAL_COMBO:* A physical card with a chip that also supports contactless payments.
            * *VIRTUAL_PAN:* A virtual card with a primary account number (PAN).
        metadata (CardResponseMetadata | Unset): Associates customer-provided metadata with the card.
        new_pan_from_card_token (str | Unset): Reissues the specified card (known as the "source" card) with a new
            primary account number (PAN).
        reissue_pan_from_card_token (str | Unset): Reissues the specified card (known as the "source" card).
        translate_pin_from_card_token (str | Unset): Copies the personal identification number (PIN) from the specified
            source card to the newly created card.
        user (UserCardHolderResponse | Unset): Contains information about a cardholder.
    """

    barcode: str
    card_product_token: str
    created_time: datetime.datetime
    expiration: str
    expiration_time: datetime.datetime
    fulfillment_status: CardResponseFulfillmentStatus
    last_four: str
    last_modified_time: datetime.datetime
    pan: str
    state: CardResponseState
    state_reason: str
    token: str
    user_token: str
    pin_is_set: bool = False
    field_3csc: str | Unset = UNSET
    account_tokens: list[str] | Unset = UNSET
    activation_actions: ActivationActions | Unset = UNSET
    bulk_issuance_token: str | Unset = UNSET
    chip_cvv_contactless_number: str | Unset = UNSET
    chip_cvv_number: str | Unset = UNSET
    contactless_exemption_counter: int | Unset = UNSET
    contactless_exemption_total_amount: float | Unset = UNSET
    contactless_exemption_transaction_currency: str | Unset = UNSET
    cvv_number: str | Unset = UNSET
    expedite: bool | Unset = False
    fulfillment: CardFulfillmentResponse | Unset = UNSET
    instrument_type: CardResponseInstrumentType | Unset = UNSET
    metadata: CardResponseMetadata | Unset = UNSET
    new_pan_from_card_token: str | Unset = UNSET
    reissue_pan_from_card_token: str | Unset = UNSET
    translate_pin_from_card_token: str | Unset = UNSET
    user: UserCardHolderResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        barcode = self.barcode

        card_product_token = self.card_product_token

        created_time = self.created_time.isoformat()

        expiration = self.expiration

        expiration_time = self.expiration_time.isoformat()

        fulfillment_status = self.fulfillment_status.value

        last_four = self.last_four

        last_modified_time = self.last_modified_time.isoformat()

        pan = self.pan

        pin_is_set = self.pin_is_set

        state = self.state.value

        state_reason = self.state_reason

        token = self.token

        user_token = self.user_token

        field_3csc = self.field_3csc

        account_tokens: list[str] | Unset = UNSET
        if not isinstance(self.account_tokens, Unset):
            account_tokens = self.account_tokens

        activation_actions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.activation_actions, Unset):
            activation_actions = self.activation_actions.to_dict()

        bulk_issuance_token = self.bulk_issuance_token

        chip_cvv_contactless_number = self.chip_cvv_contactless_number

        chip_cvv_number = self.chip_cvv_number

        contactless_exemption_counter = self.contactless_exemption_counter

        contactless_exemption_total_amount = self.contactless_exemption_total_amount

        contactless_exemption_transaction_currency = self.contactless_exemption_transaction_currency

        cvv_number = self.cvv_number

        expedite = self.expedite

        fulfillment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fulfillment, Unset):
            fulfillment = self.fulfillment.to_dict()

        instrument_type: str | Unset = UNSET
        if not isinstance(self.instrument_type, Unset):
            instrument_type = self.instrument_type.value

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        new_pan_from_card_token = self.new_pan_from_card_token

        reissue_pan_from_card_token = self.reissue_pan_from_card_token

        translate_pin_from_card_token = self.translate_pin_from_card_token

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "barcode": barcode,
                "card_product_token": card_product_token,
                "created_time": created_time,
                "expiration": expiration,
                "expiration_time": expiration_time,
                "fulfillment_status": fulfillment_status,
                "last_four": last_four,
                "last_modified_time": last_modified_time,
                "pan": pan,
                "pin_is_set": pin_is_set,
                "state": state,
                "state_reason": state_reason,
                "token": token,
                "user_token": user_token,
            }
        )
        if field_3csc is not UNSET:
            field_dict["3csc"] = field_3csc
        if account_tokens is not UNSET:
            field_dict["account_tokens"] = account_tokens
        if activation_actions is not UNSET:
            field_dict["activation_actions"] = activation_actions
        if bulk_issuance_token is not UNSET:
            field_dict["bulk_issuance_token"] = bulk_issuance_token
        if chip_cvv_contactless_number is not UNSET:
            field_dict["chip_cvv_contactless_number"] = chip_cvv_contactless_number
        if chip_cvv_number is not UNSET:
            field_dict["chip_cvv_number"] = chip_cvv_number
        if contactless_exemption_counter is not UNSET:
            field_dict["contactless_exemption_counter"] = contactless_exemption_counter
        if contactless_exemption_total_amount is not UNSET:
            field_dict["contactless_exemption_total_amount"] = contactless_exemption_total_amount
        if contactless_exemption_transaction_currency is not UNSET:
            field_dict["contactless_exemption_transaction_currency"] = contactless_exemption_transaction_currency
        if cvv_number is not UNSET:
            field_dict["cvv_number"] = cvv_number
        if expedite is not UNSET:
            field_dict["expedite"] = expedite
        if fulfillment is not UNSET:
            field_dict["fulfillment"] = fulfillment
        if instrument_type is not UNSET:
            field_dict["instrument_type"] = instrument_type
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if new_pan_from_card_token is not UNSET:
            field_dict["new_pan_from_card_token"] = new_pan_from_card_token
        if reissue_pan_from_card_token is not UNSET:
            field_dict["reissue_pan_from_card_token"] = reissue_pan_from_card_token
        if translate_pin_from_card_token is not UNSET:
            field_dict["translate_pin_from_card_token"] = translate_pin_from_card_token
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.activation_actions import ActivationActions
        from ..models.card_fulfillment_response import CardFulfillmentResponse
        from ..models.card_response_metadata import CardResponseMetadata
        from ..models.user_card_holder_response import UserCardHolderResponse

        d = dict(src_dict)
        barcode = d.pop("barcode")

        card_product_token = d.pop("card_product_token")

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        expiration = d.pop("expiration")

        expiration_time = datetime.datetime.fromisoformat(d.pop("expiration_time"))

        fulfillment_status = CardResponseFulfillmentStatus(d.pop("fulfillment_status"))

        last_four = d.pop("last_four")

        last_modified_time = datetime.datetime.fromisoformat(d.pop("last_modified_time"))

        pan = d.pop("pan")

        pin_is_set = d.pop("pin_is_set")

        state = CardResponseState(d.pop("state"))

        state_reason = d.pop("state_reason")

        token = d.pop("token")

        user_token = d.pop("user_token")

        field_3csc = d.pop("3csc", UNSET)

        account_tokens = cast(list[str], d.pop("account_tokens", UNSET))

        _activation_actions = d.pop("activation_actions", UNSET)
        activation_actions: ActivationActions | Unset
        if isinstance(_activation_actions, Unset):
            activation_actions = UNSET
        else:
            activation_actions = ActivationActions.from_dict(_activation_actions)

        bulk_issuance_token = d.pop("bulk_issuance_token", UNSET)

        chip_cvv_contactless_number = d.pop("chip_cvv_contactless_number", UNSET)

        chip_cvv_number = d.pop("chip_cvv_number", UNSET)

        contactless_exemption_counter = d.pop("contactless_exemption_counter", UNSET)

        contactless_exemption_total_amount = d.pop("contactless_exemption_total_amount", UNSET)

        contactless_exemption_transaction_currency = d.pop("contactless_exemption_transaction_currency", UNSET)

        cvv_number = d.pop("cvv_number", UNSET)

        expedite = d.pop("expedite", UNSET)

        _fulfillment = d.pop("fulfillment", UNSET)
        fulfillment: CardFulfillmentResponse | Unset
        if isinstance(_fulfillment, Unset):
            fulfillment = UNSET
        else:
            fulfillment = CardFulfillmentResponse.from_dict(_fulfillment)

        _instrument_type = d.pop("instrument_type", UNSET)
        instrument_type: CardResponseInstrumentType | Unset
        if isinstance(_instrument_type, Unset):
            instrument_type = UNSET
        else:
            instrument_type = CardResponseInstrumentType(_instrument_type)

        _metadata = d.pop("metadata", UNSET)
        metadata: CardResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CardResponseMetadata.from_dict(_metadata)

        new_pan_from_card_token = d.pop("new_pan_from_card_token", UNSET)

        reissue_pan_from_card_token = d.pop("reissue_pan_from_card_token", UNSET)

        translate_pin_from_card_token = d.pop("translate_pin_from_card_token", UNSET)

        _user = d.pop("user", UNSET)
        user: UserCardHolderResponse | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = UserCardHolderResponse.from_dict(_user)

        card_response = cls(
            barcode=barcode,
            card_product_token=card_product_token,
            created_time=created_time,
            expiration=expiration,
            expiration_time=expiration_time,
            fulfillment_status=fulfillment_status,
            last_four=last_four,
            last_modified_time=last_modified_time,
            pan=pan,
            pin_is_set=pin_is_set,
            state=state,
            state_reason=state_reason,
            token=token,
            user_token=user_token,
            field_3csc=field_3csc,
            account_tokens=account_tokens,
            activation_actions=activation_actions,
            bulk_issuance_token=bulk_issuance_token,
            chip_cvv_contactless_number=chip_cvv_contactless_number,
            chip_cvv_number=chip_cvv_number,
            contactless_exemption_counter=contactless_exemption_counter,
            contactless_exemption_total_amount=contactless_exemption_total_amount,
            contactless_exemption_transaction_currency=contactless_exemption_transaction_currency,
            cvv_number=cvv_number,
            expedite=expedite,
            fulfillment=fulfillment,
            instrument_type=instrument_type,
            metadata=metadata,
            new_pan_from_card_token=new_pan_from_card_token,
            reissue_pan_from_card_token=reissue_pan_from_card_token,
            translate_pin_from_card_token=translate_pin_from_card_token,
            user=user,
        )

        card_response.additional_properties = d
        return card_response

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
