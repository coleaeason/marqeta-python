from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cycle_type import CycleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_config_update_req import AccountConfigUpdateReq
    from ..models.account_update_req_credit_limit import AccountUpdateReqCreditLimit
    from ..models.account_usage_update_req import AccountUsageUpdateReq


T = TypeVar("T", bound="AccountUpdateReq")


@_attrs_define
class AccountUpdateReq:
    """
    Attributes:
        apr_upper_limit (float | Unset): Maximum APR percentage value that can be applied to the credit account.
        config (AccountConfigUpdateReq | Unset): Contains information relevant for updating configurations for
            electronic disclosures, fees, payment holds, and minimum payment.
        credit_limit (AccountUpdateReqCreditLimit | Unset): Contains information on the credit limit.
        latest_statement_cycle_type (CycleType | Unset): Type of cycle.

            * `BEGINNING_REVOLVING` - Account is beginning to revolve and just started carrying a balance
            from the previous month.
            * `REVOLVING` - Account is revolving and has been carrying a balance from month to month for more than one
            month.
            * `END_REVOLVING` - Account is no longer revolving and the previous month's balance is paid off.
            * `TRANSACTING` - Account is not revolving and the balance is paid off each month.
        usages (list[AccountUsageUpdateReq] | Unset): Contains one or more `usages` objects that contain information on
            how a credit account is used and what types of balances are permitted on the account.

            You can pass only one `usages` object per `usages.type`.
        user_token (str | Unset): User token tied to the credit account.
            You can only update the value of the user token for business accounts.
    """

    apr_upper_limit: float | Unset = UNSET
    config: AccountConfigUpdateReq | Unset = UNSET
    credit_limit: AccountUpdateReqCreditLimit | Unset = UNSET
    latest_statement_cycle_type: CycleType | Unset = UNSET
    usages: list[AccountUsageUpdateReq] | Unset = UNSET
    user_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apr_upper_limit = self.apr_upper_limit

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        credit_limit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_limit, Unset):
            credit_limit = self.credit_limit.to_dict()

        latest_statement_cycle_type: str | Unset = UNSET
        if not isinstance(self.latest_statement_cycle_type, Unset):
            latest_statement_cycle_type = self.latest_statement_cycle_type.value

        usages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.usages, Unset):
            usages = []
            for usages_item_data in self.usages:
                usages_item = usages_item_data.to_dict()
                usages.append(usages_item)

        user_token = self.user_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if apr_upper_limit is not UNSET:
            field_dict["apr_upper_limit"] = apr_upper_limit
        if config is not UNSET:
            field_dict["config"] = config
        if credit_limit is not UNSET:
            field_dict["credit_limit"] = credit_limit
        if latest_statement_cycle_type is not UNSET:
            field_dict["latest_statement_cycle_type"] = latest_statement_cycle_type
        if usages is not UNSET:
            field_dict["usages"] = usages
        if user_token is not UNSET:
            field_dict["user_token"] = user_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_config_update_req import AccountConfigUpdateReq
        from ..models.account_update_req_credit_limit import AccountUpdateReqCreditLimit
        from ..models.account_usage_update_req import AccountUsageUpdateReq

        d = dict(src_dict)
        apr_upper_limit = d.pop("apr_upper_limit", UNSET)

        _config = d.pop("config", UNSET)
        config: AccountConfigUpdateReq | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = AccountConfigUpdateReq.from_dict(_config)

        _credit_limit = d.pop("credit_limit", UNSET)
        credit_limit: AccountUpdateReqCreditLimit | Unset
        if isinstance(_credit_limit, Unset):
            credit_limit = UNSET
        else:
            credit_limit = AccountUpdateReqCreditLimit.from_dict(_credit_limit)

        _latest_statement_cycle_type = d.pop("latest_statement_cycle_type", UNSET)
        latest_statement_cycle_type: CycleType | Unset
        if isinstance(_latest_statement_cycle_type, Unset):
            latest_statement_cycle_type = UNSET
        else:
            latest_statement_cycle_type = CycleType(_latest_statement_cycle_type)

        _usages = d.pop("usages", UNSET)
        usages: list[AccountUsageUpdateReq] | Unset = UNSET
        if _usages is not UNSET:
            usages = []
            for usages_item_data in _usages:
                usages_item = AccountUsageUpdateReq.from_dict(usages_item_data)

                usages.append(usages_item)

        user_token = d.pop("user_token", UNSET)

        account_update_req = cls(
            apr_upper_limit=apr_upper_limit,
            config=config,
            credit_limit=credit_limit,
            latest_statement_cycle_type=latest_statement_cycle_type,
            usages=usages,
            user_token=user_token,
        )

        account_update_req.additional_properties = d
        return account_update_req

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
