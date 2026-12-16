from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bundle_resource_status import BundleResourceStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.policy_apr_response import PolicyAprResponse
    from ..models.policy_document_response import PolicyDocumentResponse
    from ..models.policy_fee_response import PolicyFeeResponse
    from ..models.policy_offer_response import PolicyOfferResponse
    from ..models.policy_product_response import PolicyProductResponse
    from ..models.policy_reward_response import PolicyRewardResponse


T = TypeVar("T", bound="BundleResponse")


@_attrs_define
class BundleResponse:
    """Contains information on a bundle.

    Attributes:
        apr_policy_detail (PolicyAprResponse | Unset): Contains information on an APR policy.
        apr_policy_token (str | Unset): Unique identifier of the bundle's APR policy.
        created_time (datetime.datetime | Unset): Date and time when the bundle was created on Marqeta's credit
            platform, in UTC.
        credit_product_policy_detail (PolicyProductResponse | Unset): Contains information on the credit product policy.
        credit_product_policy_token (str | Unset): Unique identifier of the bundle's credit product policy.
        description (str | Unset): Description of the bundle.
        document_policy_detail (PolicyDocumentResponse | Unset): Contains information on a document policy.
        document_policy_token (str | Unset): Unique identifier of the bundle's document policy.
        fee_policy_detail (PolicyFeeResponse | Unset): Contains information on a fee policy.
        fee_policy_token (str | Unset): Unique identifier of the bundle's fee policy.
        name (str | Unset): Name of the bundle.
        offer_policy_detail (PolicyOfferResponse | Unset): Contains information on an offer policy.
        offer_policy_token (str | Unset): Unique identifier of the bundle's offer policy.
        reward_policy_detail (PolicyRewardResponse | Unset): Contains information on a reward policy.
        reward_policy_token (str | Unset): Unique identifier of the bundle's reward policy.
        status (BundleResourceStatus | Unset): Status of the bundle.

            * `DRAFT` - The bundle is in the process of being created.
            * `PENDING_APPROVAL` - The bundle has been created and is awaiting approval.
            * `SENT_FOR_REVISION` - The bundle has been returned for revision.
            * `ACTIVE` - The bundle is active.
            * `REJECTED` - The bundle has been rejected; this status cannot be changed.
            * `ARCHIVED` - The previously active bundle has been archived.
            * `APPROVED` - The bundle has been approved (after having been sent for approval).
        token (str | Unset): Unique identifier of the bundle.
        updated_time (datetime.datetime | Unset): Date and time when the bundle was last updated on Marqeta's credit
            platform, in UTC.
    """

    apr_policy_detail: PolicyAprResponse | Unset = UNSET
    apr_policy_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    credit_product_policy_detail: PolicyProductResponse | Unset = UNSET
    credit_product_policy_token: str | Unset = UNSET
    description: str | Unset = UNSET
    document_policy_detail: PolicyDocumentResponse | Unset = UNSET
    document_policy_token: str | Unset = UNSET
    fee_policy_detail: PolicyFeeResponse | Unset = UNSET
    fee_policy_token: str | Unset = UNSET
    name: str | Unset = UNSET
    offer_policy_detail: PolicyOfferResponse | Unset = UNSET
    offer_policy_token: str | Unset = UNSET
    reward_policy_detail: PolicyRewardResponse | Unset = UNSET
    reward_policy_token: str | Unset = UNSET
    status: BundleResourceStatus | Unset = UNSET
    token: str | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apr_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.apr_policy_detail, Unset):
            apr_policy_detail = self.apr_policy_detail.to_dict()

        apr_policy_token = self.apr_policy_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        credit_product_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_product_policy_detail, Unset):
            credit_product_policy_detail = self.credit_product_policy_detail.to_dict()

        credit_product_policy_token = self.credit_product_policy_token

        description = self.description

        document_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document_policy_detail, Unset):
            document_policy_detail = self.document_policy_detail.to_dict()

        document_policy_token = self.document_policy_token

        fee_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee_policy_detail, Unset):
            fee_policy_detail = self.fee_policy_detail.to_dict()

        fee_policy_token = self.fee_policy_token

        name = self.name

        offer_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.offer_policy_detail, Unset):
            offer_policy_detail = self.offer_policy_detail.to_dict()

        offer_policy_token = self.offer_policy_token

        reward_policy_detail: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reward_policy_detail, Unset):
            reward_policy_detail = self.reward_policy_detail.to_dict()

        reward_policy_token = self.reward_policy_token

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        token = self.token

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if apr_policy_detail is not UNSET:
            field_dict["apr_policy_detail"] = apr_policy_detail
        if apr_policy_token is not UNSET:
            field_dict["apr_policy_token"] = apr_policy_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if credit_product_policy_detail is not UNSET:
            field_dict["credit_product_policy_detail"] = credit_product_policy_detail
        if credit_product_policy_token is not UNSET:
            field_dict["credit_product_policy_token"] = credit_product_policy_token
        if description is not UNSET:
            field_dict["description"] = description
        if document_policy_detail is not UNSET:
            field_dict["document_policy_detail"] = document_policy_detail
        if document_policy_token is not UNSET:
            field_dict["document_policy_token"] = document_policy_token
        if fee_policy_detail is not UNSET:
            field_dict["fee_policy_detail"] = fee_policy_detail
        if fee_policy_token is not UNSET:
            field_dict["fee_policy_token"] = fee_policy_token
        if name is not UNSET:
            field_dict["name"] = name
        if offer_policy_detail is not UNSET:
            field_dict["offer_policy_detail"] = offer_policy_detail
        if offer_policy_token is not UNSET:
            field_dict["offer_policy_token"] = offer_policy_token
        if reward_policy_detail is not UNSET:
            field_dict["reward_policy_detail"] = reward_policy_detail
        if reward_policy_token is not UNSET:
            field_dict["reward_policy_token"] = reward_policy_token
        if status is not UNSET:
            field_dict["status"] = status
        if token is not UNSET:
            field_dict["token"] = token
        if updated_time is not UNSET:
            field_dict["updated_time"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.policy_apr_response import PolicyAprResponse
        from ..models.policy_document_response import PolicyDocumentResponse
        from ..models.policy_fee_response import PolicyFeeResponse
        from ..models.policy_offer_response import PolicyOfferResponse
        from ..models.policy_product_response import PolicyProductResponse
        from ..models.policy_reward_response import PolicyRewardResponse

        d = dict(src_dict)
        _apr_policy_detail = d.pop("apr_policy_detail", UNSET)
        apr_policy_detail: PolicyAprResponse | Unset
        if isinstance(_apr_policy_detail, Unset):
            apr_policy_detail = UNSET
        else:
            apr_policy_detail = PolicyAprResponse.from_dict(_apr_policy_detail)

        apr_policy_token = d.pop("apr_policy_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _credit_product_policy_detail = d.pop("credit_product_policy_detail", UNSET)
        credit_product_policy_detail: PolicyProductResponse | Unset
        if isinstance(_credit_product_policy_detail, Unset):
            credit_product_policy_detail = UNSET
        else:
            credit_product_policy_detail = PolicyProductResponse.from_dict(_credit_product_policy_detail)

        credit_product_policy_token = d.pop("credit_product_policy_token", UNSET)

        description = d.pop("description", UNSET)

        _document_policy_detail = d.pop("document_policy_detail", UNSET)
        document_policy_detail: PolicyDocumentResponse | Unset
        if isinstance(_document_policy_detail, Unset):
            document_policy_detail = UNSET
        else:
            document_policy_detail = PolicyDocumentResponse.from_dict(_document_policy_detail)

        document_policy_token = d.pop("document_policy_token", UNSET)

        _fee_policy_detail = d.pop("fee_policy_detail", UNSET)
        fee_policy_detail: PolicyFeeResponse | Unset
        if isinstance(_fee_policy_detail, Unset):
            fee_policy_detail = UNSET
        else:
            fee_policy_detail = PolicyFeeResponse.from_dict(_fee_policy_detail)

        fee_policy_token = d.pop("fee_policy_token", UNSET)

        name = d.pop("name", UNSET)

        _offer_policy_detail = d.pop("offer_policy_detail", UNSET)
        offer_policy_detail: PolicyOfferResponse | Unset
        if isinstance(_offer_policy_detail, Unset):
            offer_policy_detail = UNSET
        else:
            offer_policy_detail = PolicyOfferResponse.from_dict(_offer_policy_detail)

        offer_policy_token = d.pop("offer_policy_token", UNSET)

        _reward_policy_detail = d.pop("reward_policy_detail", UNSET)
        reward_policy_detail: PolicyRewardResponse | Unset
        if isinstance(_reward_policy_detail, Unset):
            reward_policy_detail = UNSET
        else:
            reward_policy_detail = PolicyRewardResponse.from_dict(_reward_policy_detail)

        reward_policy_token = d.pop("reward_policy_token", UNSET)

        _status = d.pop("status", UNSET)
        status: BundleResourceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = BundleResourceStatus(_status)

        token = d.pop("token", UNSET)

        _updated_time = d.pop("updated_time", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        bundle_response = cls(
            apr_policy_detail=apr_policy_detail,
            apr_policy_token=apr_policy_token,
            created_time=created_time,
            credit_product_policy_detail=credit_product_policy_detail,
            credit_product_policy_token=credit_product_policy_token,
            description=description,
            document_policy_detail=document_policy_detail,
            document_policy_token=document_policy_token,
            fee_policy_detail=fee_policy_detail,
            fee_policy_token=fee_policy_token,
            name=name,
            offer_policy_detail=offer_policy_detail,
            offer_policy_token=offer_policy_token,
            reward_policy_detail=reward_policy_detail,
            reward_policy_token=reward_policy_token,
            status=status,
            token=token,
            updated_time=updated_time,
        )

        bundle_response.additional_properties = d
        return bundle_response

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
