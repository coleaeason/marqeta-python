from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.card_holder_model_gender import CardHolderModelGender
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.card_holder_model_metadata import CardHolderModelMetadata
    from ..models.identification_request_model import IdentificationRequestModel


T = TypeVar("T", bound="CardHolderModel")


@_attrs_define
class CardHolderModel:
    r"""Contains information about a cardholder.

    Attributes:
        account_holder_group_token (str | Unset): Associates the specified account holder group with the cardholder.

            Send a `GET` request to `/accountholdergroups` to retrieve account holder group tokens.
        active (bool | Unset): Specifies if the cardholder is in the `ACTIVE` state on the Marqeta platform.

            *NOTE:* Do not set the value of the `user.active` field directly.
            Instead, use the `/usertransitions` endpoints to transition user resources between statuses.
            For more information on status changes, see <</core-api/user-transitions#postUsertransitions, Create User
            Transition>>. Default: True.
        address1 (str | Unset): Cardholder's address.

            *NOTE:* Required for KYC verification (US-based cardholders only).
            Cannot perform KYC if set to a PO Box.
        address2 (str | Unset): Additional address information for the cardholder.

            *NOTE:* Cannot perform KYC if set to a PO Box.
        birth_date (str | Unset): Cardholder's date of birth.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        birth_place (str | Unset): Country where the cardholder was born.
        city (str | Unset): City where the cardholder resides.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        company (str | Unset): Company name.
        corporate_card_holder (bool | Unset): Specifies if the cardholder holds a corporate card. Default: False.
        country (str | Unset): Country where the cardholder resides.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        email (str | Unset): Valid email address of the cardholder.

            This value must be unique among users.

            *NOTE:* Required for KYC verification by certain banks (US-based cardholders only).
            To determine if you must provide an email address, contact your Marqeta representative.
        first_name (str | Unset): Cardholder's first name.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        gender (CardHolderModelGender | Unset): Gender of the cardholder.
        honorific (str | Unset): Cardholder's title or prefix: Dr., Miss, Mr., Ms., and so on.
        id_card_expiration_date (str | Unset): Expiration date of the cardholder's identification card.
        id_card_number (str | Unset): Cardholder's identification card number.
        identifications (list[IdentificationRequestModel] | Unset): One or more objects containing identifications
            associated with the cardholder.
        ip_address (str | Unset): Cardholder's IP address.
        last_name (str | Unset): Cardholder's last name.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        metadata (CardHolderModelMetadata | Unset): Associates any additional metadata you provide with the cardholder.
        middle_name (str | Unset): Cardholder's middle name.
        nationality (str | Unset): Cardholder's nationality.
        notes (str | Unset): Any additional information pertaining to the cardholder.
        parent_token (str | Unset): Unique identifier of the parent user or business resource.
            Send a `GET` request to `/users` to retrieve user resource tokens or to `/businesses` to retrieve business
            resource tokens.

            Required if `uses_parent_account = true`.
            This user or business is configured as the parent of the current user.
        passport_expiration_date (str | Unset): Expiration date of the cardholder's passport.
        passport_number (str | Unset): Cardholder's passport number.
        password (str | Unset): Password to the cardholder's user account on the Marqeta platform.

            * Must contain at least one numeral +
            * Must contain at least one lowercase letter +
            * Must contain at least one uppercase letter +
            * Must contain at least one of these symbols:   +
             `@` `#` `$` `%` `!` `^` `&` `*` `(` `)`   +
             `\` `_` `+` `~` `-` `=` `[` `]` `{` `}`   +
             `,` `;` `:` `'` `"` `.` `/` `<` `>` `?` ```
        phone (str | Unset): Telephone number of the cardholder (including area code), prepended by the `+` symbol and
            the 1- to 3-digit country calling code.
            Do not include hyphens, spaces, or parentheses.

            *NOTE:* Required for KYC verification by certain banks (US-based cardholders only).
            To determine if you must provide a phone number, contact your Marqeta representative.
        postal_code (str | Unset): Postal code of the cardholder's address.

            *NOTE:* Required for KYC verification (US-based cardholders only).
        ssn (str | Unset): Cardholder's Social Security Number (SSN) or Individual Taxpayer Identification Number
            (ITIN).
        state (str | Unset): State or province where the cardholder resides.

            *NOTE:* <</core-api/kyc-verification#_valid_state_provincial_territorial_and_federal_abbreviations, Valid two-
            character abbreviation>> required for KYC verification (US-based cardholders only).
        title (str | Unset): Professional title of the cardholder, such as Chief Comptroller.

            *NOTE:* Do not use this field for honorific titles such as Mr., Mrs., Miss, Ms., Mx., Sir, or Dame.
            Instead, add these to the `honorific` field.
        token (str | Unset): Unique identifier of the cardholder.
            If you do not include a token, the system generates one automatically.
            This token is necessary for use in other API calls, so we recommend that rather than let the system generate
            one, you use a simple string that is easy to remember.
            This value cannot be updated.
        uses_parent_account (bool | Unset): Indicates whether the child shares balances with the parent (`true`), or the
            child's balances are independent of the parent (`false`).

            If set to `true`, you must also include a `parent_token` in the request.
            This value cannot be updated. Default: False.
    """

    account_holder_group_token: str | Unset = UNSET
    active: bool | Unset = True
    address1: str | Unset = UNSET
    address2: str | Unset = UNSET
    birth_date: str | Unset = UNSET
    birth_place: str | Unset = UNSET
    city: str | Unset = UNSET
    company: str | Unset = UNSET
    corporate_card_holder: bool | Unset = False
    country: str | Unset = UNSET
    email: str | Unset = UNSET
    first_name: str | Unset = UNSET
    gender: CardHolderModelGender | Unset = UNSET
    honorific: str | Unset = UNSET
    id_card_expiration_date: str | Unset = UNSET
    id_card_number: str | Unset = UNSET
    identifications: list[IdentificationRequestModel] | Unset = UNSET
    ip_address: str | Unset = UNSET
    last_name: str | Unset = UNSET
    metadata: CardHolderModelMetadata | Unset = UNSET
    middle_name: str | Unset = UNSET
    nationality: str | Unset = UNSET
    notes: str | Unset = UNSET
    parent_token: str | Unset = UNSET
    passport_expiration_date: str | Unset = UNSET
    passport_number: str | Unset = UNSET
    password: str | Unset = UNSET
    phone: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    ssn: str | Unset = UNSET
    state: str | Unset = UNSET
    title: str | Unset = UNSET
    token: str | Unset = UNSET
    uses_parent_account: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_holder_group_token = self.account_holder_group_token

        active = self.active

        address1 = self.address1

        address2 = self.address2

        birth_date = self.birth_date

        birth_place = self.birth_place

        city = self.city

        company = self.company

        corporate_card_holder = self.corporate_card_holder

        country = self.country

        email = self.email

        first_name = self.first_name

        gender: str | Unset = UNSET
        if not isinstance(self.gender, Unset):
            gender = self.gender.value

        honorific = self.honorific

        id_card_expiration_date = self.id_card_expiration_date

        id_card_number = self.id_card_number

        identifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifications, Unset):
            identifications = []
            for identifications_item_data in self.identifications:
                identifications_item = identifications_item_data.to_dict()
                identifications.append(identifications_item)

        ip_address = self.ip_address

        last_name = self.last_name

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        middle_name = self.middle_name

        nationality = self.nationality

        notes = self.notes

        parent_token = self.parent_token

        passport_expiration_date = self.passport_expiration_date

        passport_number = self.passport_number

        password = self.password

        phone = self.phone

        postal_code = self.postal_code

        ssn = self.ssn

        state = self.state

        title = self.title

        token = self.token

        uses_parent_account = self.uses_parent_account

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_holder_group_token is not UNSET:
            field_dict["account_holder_group_token"] = account_holder_group_token
        if active is not UNSET:
            field_dict["active"] = active
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if birth_date is not UNSET:
            field_dict["birth_date"] = birth_date
        if birth_place is not UNSET:
            field_dict["birth_place"] = birth_place
        if city is not UNSET:
            field_dict["city"] = city
        if company is not UNSET:
            field_dict["company"] = company
        if corporate_card_holder is not UNSET:
            field_dict["corporate_card_holder"] = corporate_card_holder
        if country is not UNSET:
            field_dict["country"] = country
        if email is not UNSET:
            field_dict["email"] = email
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if gender is not UNSET:
            field_dict["gender"] = gender
        if honorific is not UNSET:
            field_dict["honorific"] = honorific
        if id_card_expiration_date is not UNSET:
            field_dict["id_card_expiration_date"] = id_card_expiration_date
        if id_card_number is not UNSET:
            field_dict["id_card_number"] = id_card_number
        if identifications is not UNSET:
            field_dict["identifications"] = identifications
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if middle_name is not UNSET:
            field_dict["middle_name"] = middle_name
        if nationality is not UNSET:
            field_dict["nationality"] = nationality
        if notes is not UNSET:
            field_dict["notes"] = notes
        if parent_token is not UNSET:
            field_dict["parent_token"] = parent_token
        if passport_expiration_date is not UNSET:
            field_dict["passport_expiration_date"] = passport_expiration_date
        if passport_number is not UNSET:
            field_dict["passport_number"] = passport_number
        if password is not UNSET:
            field_dict["password"] = password
        if phone is not UNSET:
            field_dict["phone"] = phone
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if ssn is not UNSET:
            field_dict["ssn"] = ssn
        if state is not UNSET:
            field_dict["state"] = state
        if title is not UNSET:
            field_dict["title"] = title
        if token is not UNSET:
            field_dict["token"] = token
        if uses_parent_account is not UNSET:
            field_dict["uses_parent_account"] = uses_parent_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.card_holder_model_metadata import CardHolderModelMetadata
        from ..models.identification_request_model import IdentificationRequestModel

        d = dict(src_dict)
        account_holder_group_token = d.pop("account_holder_group_token", UNSET)

        active = d.pop("active", UNSET)

        address1 = d.pop("address1", UNSET)

        address2 = d.pop("address2", UNSET)

        birth_date = d.pop("birth_date", UNSET)

        birth_place = d.pop("birth_place", UNSET)

        city = d.pop("city", UNSET)

        company = d.pop("company", UNSET)

        corporate_card_holder = d.pop("corporate_card_holder", UNSET)

        country = d.pop("country", UNSET)

        email = d.pop("email", UNSET)

        first_name = d.pop("first_name", UNSET)

        _gender = d.pop("gender", UNSET)
        gender: CardHolderModelGender | Unset
        if isinstance(_gender, Unset):
            gender = UNSET
        else:
            gender = CardHolderModelGender(_gender)

        honorific = d.pop("honorific", UNSET)

        id_card_expiration_date = d.pop("id_card_expiration_date", UNSET)

        id_card_number = d.pop("id_card_number", UNSET)

        _identifications = d.pop("identifications", UNSET)
        identifications: list[IdentificationRequestModel] | Unset = UNSET
        if _identifications is not UNSET:
            identifications = []
            for identifications_item_data in _identifications:
                identifications_item = IdentificationRequestModel.from_dict(identifications_item_data)

                identifications.append(identifications_item)

        ip_address = d.pop("ip_address", UNSET)

        last_name = d.pop("last_name", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CardHolderModelMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CardHolderModelMetadata.from_dict(_metadata)

        middle_name = d.pop("middle_name", UNSET)

        nationality = d.pop("nationality", UNSET)

        notes = d.pop("notes", UNSET)

        parent_token = d.pop("parent_token", UNSET)

        passport_expiration_date = d.pop("passport_expiration_date", UNSET)

        passport_number = d.pop("passport_number", UNSET)

        password = d.pop("password", UNSET)

        phone = d.pop("phone", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        ssn = d.pop("ssn", UNSET)

        state = d.pop("state", UNSET)

        title = d.pop("title", UNSET)

        token = d.pop("token", UNSET)

        uses_parent_account = d.pop("uses_parent_account", UNSET)

        card_holder_model = cls(
            account_holder_group_token=account_holder_group_token,
            active=active,
            address1=address1,
            address2=address2,
            birth_date=birth_date,
            birth_place=birth_place,
            city=city,
            company=company,
            corporate_card_holder=corporate_card_holder,
            country=country,
            email=email,
            first_name=first_name,
            gender=gender,
            honorific=honorific,
            id_card_expiration_date=id_card_expiration_date,
            id_card_number=id_card_number,
            identifications=identifications,
            ip_address=ip_address,
            last_name=last_name,
            metadata=metadata,
            middle_name=middle_name,
            nationality=nationality,
            notes=notes,
            parent_token=parent_token,
            passport_expiration_date=passport_expiration_date,
            passport_number=passport_number,
            password=password,
            phone=phone,
            postal_code=postal_code,
            ssn=ssn,
            state=state,
            title=title,
            token=token,
            uses_parent_account=uses_parent_account,
        )

        card_holder_model.additional_properties = d
        return card_holder_model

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
