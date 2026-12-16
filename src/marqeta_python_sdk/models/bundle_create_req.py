from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bundle_resource_status import BundleResourceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BundleCreateReq")


@_attrs_define
class BundleCreateReq:
    """Contains information on a bundle.

    Attributes:
        apr_policy_token (str): Unique identifier of the APR policy.
        credit_product_policy_token (str): Unique identifier of the credit product policy.
        description (str): Description of the bundle.
        document_policy_token (str): Unique identifier of the document policy.
        fee_policy_token (str): Unique identifier of the fee policy.
        name (str): Name of the bundle.
        status (BundleResourceStatus): Status of the bundle.

            * `DRAFT` - The bundle is in the process of being created.
            * `PENDING_APPROVAL` - The bundle has been created and is awaiting approval.
            * `SENT_FOR_REVISION` - The bundle has been returned for revision.
            * `ACTIVE` - The bundle is active.
            * `REJECTED` - The bundle has been rejected; this status cannot be changed.
            * `ARCHIVED` - The previously active bundle has been archived.
            * `APPROVED` - The bundle has been approved (after having been sent for approval).
        offer_policy_token (str | Unset): Unique identifier of the offer policy.
        reward_policy_token (str | Unset): Unique identifier of the reward policy.
        token (str | Unset): Unique identifier of the bundle.
    """

    apr_policy_token: str
    credit_product_policy_token: str
    description: str
    document_policy_token: str
    fee_policy_token: str
    name: str
    status: BundleResourceStatus
    offer_policy_token: str | Unset = UNSET
    reward_policy_token: str | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apr_policy_token = self.apr_policy_token

        credit_product_policy_token = self.credit_product_policy_token

        description = self.description

        document_policy_token = self.document_policy_token

        fee_policy_token = self.fee_policy_token

        name = self.name

        status = self.status.value

        offer_policy_token = self.offer_policy_token

        reward_policy_token = self.reward_policy_token

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apr_policy_token": apr_policy_token,
                "credit_product_policy_token": credit_product_policy_token,
                "description": description,
                "document_policy_token": document_policy_token,
                "fee_policy_token": fee_policy_token,
                "name": name,
                "status": status,
            }
        )
        if offer_policy_token is not UNSET:
            field_dict["offer_policy_token"] = offer_policy_token
        if reward_policy_token is not UNSET:
            field_dict["reward_policy_token"] = reward_policy_token
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        apr_policy_token = d.pop("apr_policy_token")

        credit_product_policy_token = d.pop("credit_product_policy_token")

        description = d.pop("description")

        document_policy_token = d.pop("document_policy_token")

        fee_policy_token = d.pop("fee_policy_token")

        name = d.pop("name")

        status = BundleResourceStatus(d.pop("status"))

        offer_policy_token = d.pop("offer_policy_token", UNSET)

        reward_policy_token = d.pop("reward_policy_token", UNSET)

        token = d.pop("token", UNSET)

        bundle_create_req = cls(
            apr_policy_token=apr_policy_token,
            credit_product_policy_token=credit_product_policy_token,
            description=description,
            document_policy_token=document_policy_token,
            fee_policy_token=fee_policy_token,
            name=name,
            status=status,
            offer_policy_token=offer_policy_token,
            reward_policy_token=reward_policy_token,
            token=token,
        )

        bundle_create_req.additional_properties = d
        return bundle_create_req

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
