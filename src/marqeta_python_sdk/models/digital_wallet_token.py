from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.address_verification import AddressVerification
    from ..models.device import Device
    from ..models.digital_wallet_token_metadata import DigitalWalletTokenMetadata
    from ..models.token_service_provider import TokenServiceProvider
    from ..models.transaction_device import TransactionDevice
    from ..models.user_card_holder_response import UserCardHolderResponse
    from ..models.wallet_provider_profile import WalletProviderProfile


T = TypeVar("T", bound="DigitalWalletToken")


@_attrs_define
class DigitalWalletToken:
    """Contains information about the digital wallet that funded the transaction.

    Returned for all transactions funded by a digital wallet or related to digital wallet token provisioning.

    For more on digital wallets, see the <</core-api/digital-wallets-management, Digital Wallets Management>> API
    reference and <</developer-guides/digital-wallets-and-tokenization, Digital Wallets and Tokenization>> developer
    guide.

        Attributes:
            address_verification (AddressVerification | Unset): Contains address verification information.
            card_token (str | Unset): Unique identifier of the card.
            created_time (datetime.datetime | Unset): Date and time when the digital wallet token object was created, in
                UTC.
            device (Device | Unset): Contains information related to the device being provisioned.
            fulfillment_status (str | Unset): Digital wallet token's provisioning status.

                For fulfillment status descriptions, see <</core-api/digital-wallets-
                management#postDigitalwallettokentransitions, Create digital wallet token transition>>.
            issuer_eligibility_decision (str | Unset): The Marqeta platform's decision as to whether the digital wallet
                token should be provisioned.

                * *0000* – The token should be provisioned.

                * *token.activation.verification.required* – Provisioning is pending; further action is required for completion.

                For all other values, check the value of the `fulfillment_status` field to definitively ascertain the
                provisioning outcome.

                *NOTE:* The value `invalid.cid` indicates an invalid CVV2 number.
            last_modified_time (datetime.datetime | Unset): Date and time when the digital wallet token object was last
                modified, in UTC.
            metadata (DigitalWalletTokenMetadata | Unset): Contains additional information about the digital wallet token.
            state (str | Unset): State of the digital wallet token.

                For state descriptions, see <</developer-guides/managing-the-digital-wallet-token-
                lifecycle#_transitioning_token_states, Transitioning Token States>>.
            state_reason (str | Unset): Reason why the digital wallet token transitioned to its current state.
            token (str | Unset): Unique identifier of the digital wallet token.
            token_service_provider (TokenServiceProvider | Unset): Contains information held and provided by the token
                service provider (card network).
            transaction_device (TransactionDevice | Unset): Contains information about the device used in the transaction to
                enhance the risk decisioning process.
                Use this data to improve fraud prevention and dispute resolution.
            user (UserCardHolderResponse | Unset): Contains information about a cardholder.
            wallet_provider_profile (WalletProviderProfile | Unset): Contains information held and provided by the digital
                wallet provider.
    """

    address_verification: AddressVerification | Unset = UNSET
    card_token: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    device: Device | Unset = UNSET
    fulfillment_status: str | Unset = UNSET
    issuer_eligibility_decision: str | Unset = UNSET
    last_modified_time: datetime.datetime | Unset = UNSET
    metadata: DigitalWalletTokenMetadata | Unset = UNSET
    state: str | Unset = UNSET
    state_reason: str | Unset = UNSET
    token: str | Unset = UNSET
    token_service_provider: TokenServiceProvider | Unset = UNSET
    transaction_device: TransactionDevice | Unset = UNSET
    user: UserCardHolderResponse | Unset = UNSET
    wallet_provider_profile: WalletProviderProfile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_verification, Unset):
            address_verification = self.address_verification.to_dict()

        card_token = self.card_token

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        device: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device, Unset):
            device = self.device.to_dict()

        fulfillment_status = self.fulfillment_status

        issuer_eligibility_decision = self.issuer_eligibility_decision

        last_modified_time: str | Unset = UNSET
        if not isinstance(self.last_modified_time, Unset):
            last_modified_time = self.last_modified_time.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        state = self.state

        state_reason = self.state_reason

        token = self.token

        token_service_provider: dict[str, Any] | Unset = UNSET
        if not isinstance(self.token_service_provider, Unset):
            token_service_provider = self.token_service_provider.to_dict()

        transaction_device: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_device, Unset):
            transaction_device = self.transaction_device.to_dict()

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        wallet_provider_profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.wallet_provider_profile, Unset):
            wallet_provider_profile = self.wallet_provider_profile.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if address_verification is not UNSET:
            field_dict["address_verification"] = address_verification
        if card_token is not UNSET:
            field_dict["card_token"] = card_token
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if device is not UNSET:
            field_dict["device"] = device
        if fulfillment_status is not UNSET:
            field_dict["fulfillment_status"] = fulfillment_status
        if issuer_eligibility_decision is not UNSET:
            field_dict["issuer_eligibility_decision"] = issuer_eligibility_decision
        if last_modified_time is not UNSET:
            field_dict["last_modified_time"] = last_modified_time
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if state is not UNSET:
            field_dict["state"] = state
        if state_reason is not UNSET:
            field_dict["state_reason"] = state_reason
        if token is not UNSET:
            field_dict["token"] = token
        if token_service_provider is not UNSET:
            field_dict["token_service_provider"] = token_service_provider
        if transaction_device is not UNSET:
            field_dict["transaction_device"] = transaction_device
        if user is not UNSET:
            field_dict["user"] = user
        if wallet_provider_profile is not UNSET:
            field_dict["wallet_provider_profile"] = wallet_provider_profile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_verification import AddressVerification
        from ..models.device import Device
        from ..models.digital_wallet_token_metadata import DigitalWalletTokenMetadata
        from ..models.token_service_provider import TokenServiceProvider
        from ..models.transaction_device import TransactionDevice
        from ..models.user_card_holder_response import UserCardHolderResponse
        from ..models.wallet_provider_profile import WalletProviderProfile

        d = dict(src_dict)
        _address_verification = d.pop("address_verification", UNSET)
        address_verification: AddressVerification | Unset
        if isinstance(_address_verification, Unset):
            address_verification = UNSET
        else:
            address_verification = AddressVerification.from_dict(_address_verification)

        card_token = d.pop("card_token", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _device = d.pop("device", UNSET)
        device: Device | Unset
        if isinstance(_device, Unset):
            device = UNSET
        else:
            device = Device.from_dict(_device)

        fulfillment_status = d.pop("fulfillment_status", UNSET)

        issuer_eligibility_decision = d.pop("issuer_eligibility_decision", UNSET)

        _last_modified_time = d.pop("last_modified_time", UNSET)
        last_modified_time: datetime.datetime | Unset
        if isinstance(_last_modified_time, Unset):
            last_modified_time = UNSET
        else:
            last_modified_time = datetime.datetime.fromisoformat(_last_modified_time)

        _metadata = d.pop("metadata", UNSET)
        metadata: DigitalWalletTokenMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = DigitalWalletTokenMetadata.from_dict(_metadata)

        state = d.pop("state", UNSET)

        state_reason = d.pop("state_reason", UNSET)

        token = d.pop("token", UNSET)

        _token_service_provider = d.pop("token_service_provider", UNSET)
        token_service_provider: TokenServiceProvider | Unset
        if isinstance(_token_service_provider, Unset):
            token_service_provider = UNSET
        else:
            token_service_provider = TokenServiceProvider.from_dict(_token_service_provider)

        _transaction_device = d.pop("transaction_device", UNSET)
        transaction_device: TransactionDevice | Unset
        if isinstance(_transaction_device, Unset):
            transaction_device = UNSET
        else:
            transaction_device = TransactionDevice.from_dict(_transaction_device)

        _user = d.pop("user", UNSET)
        user: UserCardHolderResponse | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = UserCardHolderResponse.from_dict(_user)

        _wallet_provider_profile = d.pop("wallet_provider_profile", UNSET)
        wallet_provider_profile: WalletProviderProfile | Unset
        if isinstance(_wallet_provider_profile, Unset):
            wallet_provider_profile = UNSET
        else:
            wallet_provider_profile = WalletProviderProfile.from_dict(_wallet_provider_profile)

        digital_wallet_token = cls(
            address_verification=address_verification,
            card_token=card_token,
            created_time=created_time,
            device=device,
            fulfillment_status=fulfillment_status,
            issuer_eligibility_decision=issuer_eligibility_decision,
            last_modified_time=last_modified_time,
            metadata=metadata,
            state=state,
            state_reason=state_reason,
            token=token,
            token_service_provider=token_service_provider,
            transaction_device=transaction_device,
            user=user,
            wallet_provider_profile=wallet_provider_profile,
        )

        digital_wallet_token.additional_properties = d
        return digital_wallet_token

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
