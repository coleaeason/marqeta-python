from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jit_funding_api_decline_reason import JitFundingApiDeclineReason
from ..models.jit_funding_api_method import JitFundingApiMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jit_account_name_verification import JitAccountNameVerification
    from ..models.jit_address_verification import JitAddressVerification
    from ..models.jit_funding_api_balances import JitFundingApiBalances


T = TypeVar("T", bound="JitFundingApi")


@_attrs_define
class JitFundingApi:
    """Contains information about the JIT Funding load event, in which funds are loaded into an account.

    This object is returned if your program uses JIT Funding.

        Attributes:
            amount (float): Requested amount of funding.
            method (JitFundingApiMethod): JIT Funding response type.
                See <</core-api/gateway-jit-funding-messages#_the_jit_funding_object, The jit_funding object>> for the purpose,
                funding event type, and description of each method.
            token (str): Existing JIT Funding token matching the `funding.gateway_log.transaction_id` field of the
                associated GPA order.

                *NOTE:* The `transaction_id` field updates if a subsequent JIT Funding message associated with that GPA order is
                sent.
                If multiple JIT Funding messages are associated with the same GPA order, the `transaction_id` field matches the
                token of the most recent message.
            user_token (str): Holder of the user account that was funded.
            account_name_verification (JitAccountNameVerification | Unset): Contains account name verification data used to
                make JIT Funding decisions from one of the following objects:

                * The `gateway` object, which contains account name verification data from your JIT Funding gateway.
                * The `issuer` object, which contains account name verification data from the Marqeta platform.
                * The `request` object, which contains account name verification data as it appears in a JIT Funding request.
            acting_user_token (str | Unset): User who conducted the transaction.

                Can be a child user configured to share its parent's account balance.
            address_verification (JitAddressVerification | Unset): Contains address verification data used to make JIT
                Funding decisions.
            anticipated_amount_supported (bool | Unset):
            balances (JitFundingApiBalances | Unset): Contains the GPA's balance details.
            business_token (str | Unset): Holder of the business account that was funded.
            decline_reason (JitFundingApiDeclineReason | Unset): Reason why the transaction was declined.
            incremental_authorization_jit_funding_tokens (list[str] | Unset): Array of tokens referencing the JIT Funding
                tokens of all previous associated incremental authorization JIT Funding requests.
                Useful for ascertaining the final transaction amount when the original amount was incremented.
            jit_account_name_verification (JitAccountNameVerification | Unset): Contains account name verification data used
                to make JIT Funding decisions from one of the following objects:

                * The `gateway` object, which contains account name verification data from your JIT Funding gateway.
                * The `issuer` object, which contains account name verification data from the Marqeta platform.
                * The `request` object, which contains account name verification data as it appears in a JIT Funding request.
            memo (str | Unset): Additional information that describes the JIT Funding transaction.
            original_jit_funding_token (str | Unset): Unique identifier of the first associated JIT Funding message.
                Useful for correlating related JIT Funding messages (that is, those associated with the same GPA order).
                Not included in the first of any set of related messages.
            tags (str | Unset): Customer-defined tags related to the JIT Funding transaction.
    """

    amount: float
    method: JitFundingApiMethod
    token: str
    user_token: str
    account_name_verification: JitAccountNameVerification | Unset = UNSET
    acting_user_token: str | Unset = UNSET
    address_verification: JitAddressVerification | Unset = UNSET
    anticipated_amount_supported: bool | Unset = UNSET
    balances: JitFundingApiBalances | Unset = UNSET
    business_token: str | Unset = UNSET
    decline_reason: JitFundingApiDeclineReason | Unset = UNSET
    incremental_authorization_jit_funding_tokens: list[str] | Unset = UNSET
    jit_account_name_verification: JitAccountNameVerification | Unset = UNSET
    memo: str | Unset = UNSET
    original_jit_funding_token: str | Unset = UNSET
    tags: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        method = self.method.value

        token = self.token

        user_token = self.user_token

        account_name_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_name_verification, Unset):
            account_name_verification = self.account_name_verification.to_dict()

        acting_user_token = self.acting_user_token

        address_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_verification, Unset):
            address_verification = self.address_verification.to_dict()

        anticipated_amount_supported = self.anticipated_amount_supported

        balances: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balances, Unset):
            balances = self.balances.to_dict()

        business_token = self.business_token

        decline_reason: str | Unset = UNSET
        if not isinstance(self.decline_reason, Unset):
            decline_reason = self.decline_reason.value

        incremental_authorization_jit_funding_tokens: list[str] | Unset = UNSET
        if not isinstance(self.incremental_authorization_jit_funding_tokens, Unset):
            incremental_authorization_jit_funding_tokens = self.incremental_authorization_jit_funding_tokens

        jit_account_name_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jit_account_name_verification, Unset):
            jit_account_name_verification = self.jit_account_name_verification.to_dict()

        memo = self.memo

        original_jit_funding_token = self.original_jit_funding_token

        tags = self.tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "method": method,
                "token": token,
                "user_token": user_token,
            }
        )
        if account_name_verification is not UNSET:
            field_dict["account_name_verification"] = account_name_verification
        if acting_user_token is not UNSET:
            field_dict["acting_user_token"] = acting_user_token
        if address_verification is not UNSET:
            field_dict["address_verification"] = address_verification
        if anticipated_amount_supported is not UNSET:
            field_dict["anticipated_amount_supported"] = anticipated_amount_supported
        if balances is not UNSET:
            field_dict["balances"] = balances
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if decline_reason is not UNSET:
            field_dict["decline_reason"] = decline_reason
        if incremental_authorization_jit_funding_tokens is not UNSET:
            field_dict["incremental_authorization_jit_funding_tokens"] = incremental_authorization_jit_funding_tokens
        if jit_account_name_verification is not UNSET:
            field_dict["jit_account_name_verification"] = jit_account_name_verification
        if memo is not UNSET:
            field_dict["memo"] = memo
        if original_jit_funding_token is not UNSET:
            field_dict["original_jit_funding_token"] = original_jit_funding_token
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jit_account_name_verification import JitAccountNameVerification
        from ..models.jit_address_verification import JitAddressVerification
        from ..models.jit_funding_api_balances import JitFundingApiBalances

        d = dict(src_dict)
        amount = d.pop("amount")

        method = JitFundingApiMethod(d.pop("method"))

        token = d.pop("token")

        user_token = d.pop("user_token")

        _account_name_verification = d.pop("account_name_verification", UNSET)
        account_name_verification: JitAccountNameVerification | Unset
        if isinstance(_account_name_verification, Unset):
            account_name_verification = UNSET
        else:
            account_name_verification = JitAccountNameVerification.from_dict(_account_name_verification)

        acting_user_token = d.pop("acting_user_token", UNSET)

        _address_verification = d.pop("address_verification", UNSET)
        address_verification: JitAddressVerification | Unset
        if isinstance(_address_verification, Unset):
            address_verification = UNSET
        else:
            address_verification = JitAddressVerification.from_dict(_address_verification)

        anticipated_amount_supported = d.pop("anticipated_amount_supported", UNSET)

        _balances = d.pop("balances", UNSET)
        balances: JitFundingApiBalances | Unset
        if isinstance(_balances, Unset):
            balances = UNSET
        else:
            balances = JitFundingApiBalances.from_dict(_balances)

        business_token = d.pop("business_token", UNSET)

        _decline_reason = d.pop("decline_reason", UNSET)
        decline_reason: JitFundingApiDeclineReason | Unset
        if isinstance(_decline_reason, Unset):
            decline_reason = UNSET
        else:
            decline_reason = JitFundingApiDeclineReason(_decline_reason)

        incremental_authorization_jit_funding_tokens = cast(
            list[str], d.pop("incremental_authorization_jit_funding_tokens", UNSET)
        )

        _jit_account_name_verification = d.pop("jit_account_name_verification", UNSET)
        jit_account_name_verification: JitAccountNameVerification | Unset
        if isinstance(_jit_account_name_verification, Unset):
            jit_account_name_verification = UNSET
        else:
            jit_account_name_verification = JitAccountNameVerification.from_dict(_jit_account_name_verification)

        memo = d.pop("memo", UNSET)

        original_jit_funding_token = d.pop("original_jit_funding_token", UNSET)

        tags = d.pop("tags", UNSET)

        jit_funding_api = cls(
            amount=amount,
            method=method,
            token=token,
            user_token=user_token,
            account_name_verification=account_name_verification,
            acting_user_token=acting_user_token,
            address_verification=address_verification,
            anticipated_amount_supported=anticipated_amount_supported,
            balances=balances,
            business_token=business_token,
            decline_reason=decline_reason,
            incremental_authorization_jit_funding_tokens=incremental_authorization_jit_funding_tokens,
            jit_account_name_verification=jit_account_name_verification,
            memo=memo,
            original_jit_funding_token=original_jit_funding_token,
            tags=tags,
        )

        jit_funding_api.additional_properties = d
        return jit_funding_api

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
