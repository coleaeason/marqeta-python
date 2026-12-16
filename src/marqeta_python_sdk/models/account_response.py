from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_status_enum import AccountStatusEnum
from ..models.account_type import AccountType
from ..models.currency_code import CurrencyCode
from ..models.cycle_type import CycleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_config_response import AccountConfigResponse
    from ..models.account_usage_response import AccountUsageResponse
    from ..models.max_apr_schedules_response import MaxAPRSchedulesResponse


T = TypeVar("T", bound="AccountResponse")


@_attrs_define
class AccountResponse:
    """Contains information on a credit account.

    Attributes:
        config (AccountConfigResponse): Contains information returned when configuring an account's billing cycle day,
            payment due day, fees, and more.
        created_time (datetime.datetime): Date and time when the credit account was created on Marqeta's credit
            platform, in UTC.
        currency_code (CurrencyCode): Valid three-digit link:https://www.iso.org/iso-4217-currency-codes.html[ISO 4217
            currency code, window="_blank"].
        status (AccountStatusEnum): Status of the credit account.

            *NOTE* `CHARGE_OFF` is not an allowable value for `original_status`.
        token (str): Unique identifier of the credit account.
        type_ (AccountType): Type of credit account.
        updated_time (datetime.datetime): Date and time when the credit account was last updated on Marqeta's credit
            platform, in UTC.
        activation_time (datetime.datetime | Unset): Date and time when the credit account was activated on Marqeta's
            credit platform, in UTC.
        apr_upper_limit (float | Unset): Maximum APR percentage value that can be applied to the credit account.
        available_credit (float | Unset): Amount of credit available for use on the credit account.
            Optional for light responses.
        bundle_token (str | Unset): Unique identifier of the associated bundle product.
        business_substatuses (list[str] | Unset): Substatuses of the business under the credit account.
        business_token (str | Unset): Unique identifier of the parent business program.

            Either a `user_token` or `business_token` is returned, not both.
        credit_limit (float | Unset): Maximum balance the credit account can carry.
            Optional for light responses.
        credit_product_token (str | Unset): Unique identifier of the associated credit product.
        current_balance (float | Unset): Current purchase balance on the credit account.
            Optional for light responses.
        description (str | Unset): Description for the credit account.
        external_offer_id (str | Unset): Unique identifier you provide of the associated external credit offer.
        latest_statement_cycle_type (CycleType | Unset): Type of cycle.

            * `BEGINNING_REVOLVING` - Account is beginning to revolve and just started carrying a balance
            from the previous month.
            * `REVOLVING` - Account is revolving and has been carrying a balance from month to month for more than one
            month.
            * `END_REVOLVING` - Account is no longer revolving and the previous month's balance is paid off.
            * `TRANSACTING` - Account is not revolving and the balance is paid off each month.
        max_apr_schedules (list[MaxAPRSchedulesResponse] | Unset): Contains `max_apr_schedule` objects, which provide
            information about any temporary overrides of the APRs on the credit account.
            This could include special APR rates due to `account/user` substatus changes.
        name (str | Unset): Name of the credit account.
        remaining_min_payment_due (float | Unset): Amount remaining on the latest statement's minimum payment after it
            is adjusted for payments, returned payments, and applicable credits that occurred after the latest statement's
            closing date.
            Optional for light responses.
        remaining_statement_balance (float | Unset): Amount remaining on the latest statement's balance after it is
            adjusted for payments, returned payments, and applicable credits that occurred after the latest statement's
            closing date.
            Optional for light responses.
        secured_account_token (str | Unset): Unique identifier of the secured account.
        substatuses (list[str] | Unset): Substatuses of the credit account.
        usages (list[AccountUsageResponse] | Unset): Contains one or more `usages` objects that contain information on
            how a credit account is used and what types of balances are permitted on the account.
            Optional for light responses.
        user_substatuses (list[str] | Unset): Substatuses of the users under the credit account.
        user_token (str | Unset): Unique identifier of the primary account holder or an administrative user of a
            business account.

            Either a `user_token` or `business_token` is returned, not both.
    """

    config: AccountConfigResponse
    created_time: datetime.datetime
    currency_code: CurrencyCode
    status: AccountStatusEnum
    token: str
    type_: AccountType
    updated_time: datetime.datetime
    activation_time: datetime.datetime | Unset = UNSET
    apr_upper_limit: float | Unset = UNSET
    available_credit: float | Unset = UNSET
    bundle_token: str | Unset = UNSET
    business_substatuses: list[str] | Unset = UNSET
    business_token: str | Unset = UNSET
    credit_limit: float | Unset = UNSET
    credit_product_token: str | Unset = UNSET
    current_balance: float | Unset = UNSET
    description: str | Unset = UNSET
    external_offer_id: str | Unset = UNSET
    latest_statement_cycle_type: CycleType | Unset = UNSET
    max_apr_schedules: list[MaxAPRSchedulesResponse] | Unset = UNSET
    name: str | Unset = UNSET
    remaining_min_payment_due: float | Unset = UNSET
    remaining_statement_balance: float | Unset = UNSET
    secured_account_token: str | Unset = UNSET
    substatuses: list[str] | Unset = UNSET
    usages: list[AccountUsageResponse] | Unset = UNSET
    user_substatuses: list[str] | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        created_time = self.created_time.isoformat()

        currency_code = self.currency_code.value

        status = self.status.value

        token = self.token

        type_ = self.type_.value

        updated_time = self.updated_time.isoformat()

        activation_time: str | Unset = UNSET
        if not isinstance(self.activation_time, Unset):
            activation_time = self.activation_time.isoformat()

        apr_upper_limit = self.apr_upper_limit

        available_credit = self.available_credit

        bundle_token = self.bundle_token

        business_substatuses: list[str] | Unset = UNSET
        if not isinstance(self.business_substatuses, Unset):
            business_substatuses = self.business_substatuses

        business_token = self.business_token

        credit_limit = self.credit_limit

        credit_product_token = self.credit_product_token

        current_balance = self.current_balance

        description = self.description

        external_offer_id = self.external_offer_id

        latest_statement_cycle_type: str | Unset = UNSET
        if not isinstance(self.latest_statement_cycle_type, Unset):
            latest_statement_cycle_type = self.latest_statement_cycle_type.value

        max_apr_schedules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.max_apr_schedules, Unset):
            max_apr_schedules = []
            for max_apr_schedules_item_data in self.max_apr_schedules:
                max_apr_schedules_item = max_apr_schedules_item_data.to_dict()
                max_apr_schedules.append(max_apr_schedules_item)

        name = self.name

        remaining_min_payment_due = self.remaining_min_payment_due

        remaining_statement_balance = self.remaining_statement_balance

        secured_account_token = self.secured_account_token

        substatuses: list[str] | Unset = UNSET
        if not isinstance(self.substatuses, Unset):
            substatuses = self.substatuses

        usages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.usages, Unset):
            usages = []
            for usages_item_data in self.usages:
                usages_item = usages_item_data.to_dict()
                usages.append(usages_item)

        user_substatuses: list[str] | Unset = UNSET
        if not isinstance(self.user_substatuses, Unset):
            user_substatuses = self.user_substatuses

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "created_time": created_time,
                "currency_code": currency_code,
                "status": status,
                "token": token,
                "type": type_,
                "updated_time": updated_time,
            }
        )
        if activation_time is not UNSET:
            field_dict["activation_time"] = activation_time
        if apr_upper_limit is not UNSET:
            field_dict["apr_upper_limit"] = apr_upper_limit
        if available_credit is not UNSET:
            field_dict["available_credit"] = available_credit
        if bundle_token is not UNSET:
            field_dict["bundle_token"] = bundle_token
        if business_substatuses is not UNSET:
            field_dict["business_substatuses"] = business_substatuses
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if credit_limit is not UNSET:
            field_dict["credit_limit"] = credit_limit
        if credit_product_token is not UNSET:
            field_dict["credit_product_token"] = credit_product_token
        if current_balance is not UNSET:
            field_dict["current_balance"] = current_balance
        if description is not UNSET:
            field_dict["description"] = description
        if external_offer_id is not UNSET:
            field_dict["external_offer_id"] = external_offer_id
        if latest_statement_cycle_type is not UNSET:
            field_dict["latest_statement_cycle_type"] = latest_statement_cycle_type
        if max_apr_schedules is not UNSET:
            field_dict["max_apr_schedules"] = max_apr_schedules
        if name is not UNSET:
            field_dict["name"] = name
        if remaining_min_payment_due is not UNSET:
            field_dict["remaining_min_payment_due"] = remaining_min_payment_due
        if remaining_statement_balance is not UNSET:
            field_dict["remaining_statement_balance"] = remaining_statement_balance
        if secured_account_token is not UNSET:
            field_dict["secured_account_token"] = secured_account_token
        if substatuses is not UNSET:
            field_dict["substatuses"] = substatuses
        if usages is not UNSET:
            field_dict["usages"] = usages
        if user_substatuses is not UNSET:
            field_dict["user_substatuses"] = user_substatuses
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_config_response import AccountConfigResponse
        from ..models.account_usage_response import AccountUsageResponse
        from ..models.max_apr_schedules_response import MaxAPRSchedulesResponse

        d = dict(src_dict)
        config = AccountConfigResponse.from_dict(d.pop("config"))

        created_time = datetime.datetime.fromisoformat(d.pop("created_time"))

        currency_code = CurrencyCode(d.pop("currency_code"))

        status = AccountStatusEnum(d.pop("status"))

        token = d.pop("token")

        type_ = AccountType(d.pop("type"))

        updated_time = datetime.datetime.fromisoformat(d.pop("updated_time"))

        _activation_time = d.pop("activation_time", UNSET)
        activation_time: datetime.datetime | Unset
        if isinstance(_activation_time, Unset):
            activation_time = UNSET
        else:
            activation_time = datetime.datetime.fromisoformat(_activation_time)

        apr_upper_limit = d.pop("apr_upper_limit", UNSET)

        available_credit = d.pop("available_credit", UNSET)

        bundle_token = d.pop("bundle_token", UNSET)

        business_substatuses = cast(list[str], d.pop("business_substatuses", UNSET))

        business_token = d.pop("business_token", UNSET)

        credit_limit = d.pop("credit_limit", UNSET)

        credit_product_token = d.pop("credit_product_token", UNSET)

        current_balance = d.pop("current_balance", UNSET)

        description = d.pop("description", UNSET)

        external_offer_id = d.pop("external_offer_id", UNSET)

        _latest_statement_cycle_type = d.pop("latest_statement_cycle_type", UNSET)
        latest_statement_cycle_type: CycleType | Unset
        if isinstance(_latest_statement_cycle_type, Unset):
            latest_statement_cycle_type = UNSET
        else:
            latest_statement_cycle_type = CycleType(_latest_statement_cycle_type)

        _max_apr_schedules = d.pop("max_apr_schedules", UNSET)
        max_apr_schedules: list[MaxAPRSchedulesResponse] | Unset = UNSET
        if _max_apr_schedules is not UNSET:
            max_apr_schedules = []
            for max_apr_schedules_item_data in _max_apr_schedules:
                max_apr_schedules_item = MaxAPRSchedulesResponse.from_dict(max_apr_schedules_item_data)

                max_apr_schedules.append(max_apr_schedules_item)

        name = d.pop("name", UNSET)

        remaining_min_payment_due = d.pop("remaining_min_payment_due", UNSET)

        remaining_statement_balance = d.pop("remaining_statement_balance", UNSET)

        secured_account_token = d.pop("secured_account_token", UNSET)

        substatuses = cast(list[str], d.pop("substatuses", UNSET))

        _usages = d.pop("usages", UNSET)
        usages: list[AccountUsageResponse] | Unset = UNSET
        if _usages is not UNSET:
            usages = []
            for usages_item_data in _usages:
                usages_item = AccountUsageResponse.from_dict(usages_item_data)

                usages.append(usages_item)

        user_substatuses = cast(list[str], d.pop("user_substatuses", UNSET))

        user_token = d.pop("user_token", UNSET)

        account_response = cls(
            config=config,
            created_time=created_time,
            currency_code=currency_code,
            status=status,
            token=token,
            type_=type_,
            updated_time=updated_time,
            activation_time=activation_time,
            apr_upper_limit=apr_upper_limit,
            available_credit=available_credit,
            bundle_token=bundle_token,
            business_substatuses=business_substatuses,
            business_token=business_token,
            credit_limit=credit_limit,
            credit_product_token=credit_product_token,
            current_balance=current_balance,
            description=description,
            external_offer_id=external_offer_id,
            latest_statement_cycle_type=latest_statement_cycle_type,
            max_apr_schedules=max_apr_schedules,
            name=name,
            remaining_min_payment_due=remaining_min_payment_due,
            remaining_statement_balance=remaining_statement_balance,
            secured_account_token=secured_account_token,
            substatuses=substatuses,
            usages=usages,
            user_substatuses=user_substatuses,
            user_token=user_token,
        )

        account_response.additional_properties = d
        return account_response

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
