from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.velocity_control_update_request_velocity_window import VelocityControlUpdateRequestVelocityWindow
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.merchant_scope import MerchantScope
    from ..models.money_in_transaction import MoneyInTransaction
    from ..models.spend_control_association import SpendControlAssociation


T = TypeVar("T", bound="VelocityControlUpdateRequest")


@_attrs_define
class VelocityControlUpdateRequest:
    """
    Attributes:
        token (str): Unique identifier of the velocity control resource.
        active (bool | Unset): Indicates whether the velocity control is active.
        amount_limit (float | Unset): Maximum monetary sum that can be cleared within the time period defined by the
            `velocity_window` field.
            Refunds and reversals cannot exceed this limit.
        approvals_only (bool | Unset): If set to `true`, only approved transactions are subject to control.
            If set to `false`, only declined transactions are subject to control.
        association (SpendControlAssociation | Unset): Defines the group of users to which the velocity control applies.
        currency_code (str | Unset): Three-character ISO 4217 currency code.
        include_cashback (bool | Unset): If set to `true`, the cashback components of point-of-sale transactions are
            subject to control.
        include_credits (bool | Unset): If set to `true`, original credit transactions are subject to control.
            Your request can contain either a `money_in_transaction` object or the `include_credits` field, not both.
        include_purchases (bool | Unset): If set to `true`, the following transactions are subject to control:

            * *Account funding:* All account funding transactions
            * *Cashback:* Only the purchase component of cashback transactions
            * *Purchase transactions:* All authorizations, PIN debit transactions, and incremental transactions
            * *Quasi-cash:* All quasi-cash transactions
            * *Refunds:* All refund transactions (see <</developer-guides/controlling-
            spending#_controls_to_limit_amount_and_frequency_of_spending, Controls to limit amount and frequency of
            spending>> for more information)
            * *Reversals:* All reversal transactions
        include_transfers (bool | Unset): If set to `true`, account-to-account transfers are subject to control.
            Account-to-account transfers are not currently supported.
        include_withdrawals (bool | Unset): If set to `true`, ATM withdrawals are subject to control.
        merchant_scope (MerchantScope | Unset): Defines the group of merchants to which the velocity control applies.

            Populate no more than one field of the `merchant_scope` object.
            If no fields are populated, the velocity control applies to all merchants.
        money_in_transaction (MoneyInTransaction | Unset): Defines the original credit transaction (OCT) types that are
            subject to velocity control.
            Your request can contain either a `money_in_transaction` object or the `include_credits` field, not both.
        name (str | Unset): Description of how the velocity control restricts spending.
            For example, "Max spend of $500 per day" or "Max spend of $5000 per month for non-exempt employees".

            Ensure that the description you provide here adequately captures the kind of restriction exerted by this
            velocity control, because the Marqeta platform will send this information to you in a webhook in the event that
            the transaction authorization attempt is declined by the velocity control.

            *NOTE:* This field is very important.
            If your program has multiple velocity controls in place, it is not always clear which one prevented the
            transaction from being approved.
            Adding specific details to this field gives you more contextual information when debugging or monitoring
            declined authorization attempts.
        usage_limit (int | Unset): Maximum number of times a card can be used within the time period defined by the
            `velocity_window` field.

            If `velocity_window` is set to `TRANSACTION`, do not include a `usage_limit` in your request.
        velocity_window (VelocityControlUpdateRequestVelocityWindow | Unset): Defines the time period to which the
            `amount_limit` and `usage_limit` fields apply:

            * *DAY* – one day; days begin at 00:00:00 UTC.
            * *WEEK* – one week; weeks begin Sundays at 00:00:00 UTC.
            * *MONTH* – one month; months begin on the first day of month at 00:00:00 UTC.
            * *LIFETIME* – forever; time period never expires.
            * *TRANSACTION* – a single transaction.

            // (2023-05-03): This statement was validated by Processing, as part of a customer inquiry.
            *NOTE:* If set to `DAY`, `WEEK`, or `MONTH`, the velocity control takes effect retroactively from the beginning
            of the specified period.
            The amount and usage data already collected within the first period is counted toward the limits.
            If set to `LIFETIME`, the velocity control only applies to transactions on or after the date and time that the
            velocity control was created.
            `LIFETIME` velocity controls are not retroactively applied to historical transactions.

            // (2023-05-03): Commenting this note out, as it is untrue in testing as reported by customers and confirmed by
            transaction engine team
            //*NOTE:* Editing any of the following fields on a velocity control resets its usage and amount count to 0:

            //* `merchant_scope.mcc`
            //* `merchant_scope.mid`
            //* `merchant_scope.mcc_group`
            //* `association.user_token`
            //* `association.card_product_token`
    """

    token: str
    active: bool | Unset = UNSET
    amount_limit: float | Unset = UNSET
    approvals_only: bool | Unset = UNSET
    association: SpendControlAssociation | Unset = UNSET
    currency_code: str | Unset = UNSET
    include_cashback: bool | Unset = UNSET
    include_credits: bool | Unset = UNSET
    include_purchases: bool | Unset = UNSET
    include_transfers: bool | Unset = UNSET
    include_withdrawals: bool | Unset = UNSET
    merchant_scope: MerchantScope | Unset = UNSET
    money_in_transaction: MoneyInTransaction | Unset = UNSET
    name: str | Unset = UNSET
    usage_limit: int | Unset = UNSET
    velocity_window: VelocityControlUpdateRequestVelocityWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        active = self.active

        amount_limit = self.amount_limit

        approvals_only = self.approvals_only

        association: dict[str, Any] | Unset = UNSET
        if not isinstance(self.association, Unset):
            association = self.association.to_dict()

        currency_code = self.currency_code

        include_cashback = self.include_cashback

        include_credits = self.include_credits

        include_purchases = self.include_purchases

        include_transfers = self.include_transfers

        include_withdrawals = self.include_withdrawals

        merchant_scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant_scope, Unset):
            merchant_scope = self.merchant_scope.to_dict()

        money_in_transaction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.money_in_transaction, Unset):
            money_in_transaction = self.money_in_transaction.to_dict()

        name = self.name

        usage_limit = self.usage_limit

        velocity_window: str | Unset = UNSET
        if not isinstance(self.velocity_window, Unset):
            velocity_window = self.velocity_window.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if amount_limit is not UNSET:
            field_dict["amount_limit"] = amount_limit
        if approvals_only is not UNSET:
            field_dict["approvals_only"] = approvals_only
        if association is not UNSET:
            field_dict["association"] = association
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if include_cashback is not UNSET:
            field_dict["include_cashback"] = include_cashback
        if include_credits is not UNSET:
            field_dict["include_credits"] = include_credits
        if include_purchases is not UNSET:
            field_dict["include_purchases"] = include_purchases
        if include_transfers is not UNSET:
            field_dict["include_transfers"] = include_transfers
        if include_withdrawals is not UNSET:
            field_dict["include_withdrawals"] = include_withdrawals
        if merchant_scope is not UNSET:
            field_dict["merchant_scope"] = merchant_scope
        if money_in_transaction is not UNSET:
            field_dict["money_in_transaction"] = money_in_transaction
        if name is not UNSET:
            field_dict["name"] = name
        if usage_limit is not UNSET:
            field_dict["usage_limit"] = usage_limit
        if velocity_window is not UNSET:
            field_dict["velocity_window"] = velocity_window

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.merchant_scope import MerchantScope
        from ..models.money_in_transaction import MoneyInTransaction
        from ..models.spend_control_association import SpendControlAssociation

        d = dict(src_dict)
        token = d.pop("token")

        active = d.pop("active", UNSET)

        amount_limit = d.pop("amount_limit", UNSET)

        approvals_only = d.pop("approvals_only", UNSET)

        _association = d.pop("association", UNSET)
        association: SpendControlAssociation | Unset
        if isinstance(_association, Unset):
            association = UNSET
        else:
            association = SpendControlAssociation.from_dict(_association)

        currency_code = d.pop("currency_code", UNSET)

        include_cashback = d.pop("include_cashback", UNSET)

        include_credits = d.pop("include_credits", UNSET)

        include_purchases = d.pop("include_purchases", UNSET)

        include_transfers = d.pop("include_transfers", UNSET)

        include_withdrawals = d.pop("include_withdrawals", UNSET)

        _merchant_scope = d.pop("merchant_scope", UNSET)
        merchant_scope: MerchantScope | Unset
        if isinstance(_merchant_scope, Unset):
            merchant_scope = UNSET
        else:
            merchant_scope = MerchantScope.from_dict(_merchant_scope)

        _money_in_transaction = d.pop("money_in_transaction", UNSET)
        money_in_transaction: MoneyInTransaction | Unset
        if isinstance(_money_in_transaction, Unset):
            money_in_transaction = UNSET
        else:
            money_in_transaction = MoneyInTransaction.from_dict(_money_in_transaction)

        name = d.pop("name", UNSET)

        usage_limit = d.pop("usage_limit", UNSET)

        _velocity_window = d.pop("velocity_window", UNSET)
        velocity_window: VelocityControlUpdateRequestVelocityWindow | Unset
        if isinstance(_velocity_window, Unset):
            velocity_window = UNSET
        else:
            velocity_window = VelocityControlUpdateRequestVelocityWindow(_velocity_window)

        velocity_control_update_request = cls(
            token=token,
            active=active,
            amount_limit=amount_limit,
            approvals_only=approvals_only,
            association=association,
            currency_code=currency_code,
            include_cashback=include_cashback,
            include_credits=include_credits,
            include_purchases=include_purchases,
            include_transfers=include_transfers,
            include_withdrawals=include_withdrawals,
            merchant_scope=merchant_scope,
            money_in_transaction=money_in_transaction,
            name=name,
            usage_limit=usage_limit,
            velocity_window=velocity_window,
        )

        velocity_control_update_request.additional_properties = d
        return velocity_control_update_request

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
