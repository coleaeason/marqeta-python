from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sending_provisioning_data_to_google_pay_backend_request_card_setting import (
    SendingProvisioningDataToGooglePayBackendRequestCardSetting,
)
from ..models.sending_provisioning_data_to_google_pay_backend_request_token_setting import (
    SendingProvisioningDataToGooglePayBackendRequestTokenSetting,
)

T = TypeVar("T", bound="SendingProvisioningDataToGooglePayBackendRequest")


@_attrs_define
class SendingProvisioningDataToGooglePayBackendRequest:
    """
    Attributes:
        card_setting (SendingProvisioningDataToGooglePayBackendRequestCardSetting): Indicates if the Funding Primary
            Account Number (FPAN) will be attempted.

            * *1* - FPAN save will be attempted.
            * *0* - FPAN save will not be attempted.
        card_token (str): Unique identifier of the card resource. Example: 5855opl9-abcc-4cb7-a330-xyze5799ea5.
        client_session_id (str): String provided by Google Wallet that identifies the client session. Example:
            5855opl9-abcc-4cb7-a330-xyze5799ea5.
        integrator_id (str): Google-assigned string that uniquely identifies both the integrator that is initiating the
            session and the issuer of the card. Example: ACMEISSUER_1.
        public_device_id (str): String provided by Google Wallet that identifies the Android device that will receive
            the digital wallet token. Example: 5855opl9-abcc-4cb7-a330-xyze5799ea5.
        public_wallet_id (str): String provided by Google Wallet that identifies the device-scoped wallet that receives
            the digital wallet token. Example: 5855opl9-abcc-4cb7-a330-xyze5799ea5.
        server_session_id (str): String provided by Google Wallet that identifies the backend session. Example:
            8c84fab9-889c-4cb7-a330-accac5799ea5.
        token_setting (SendingProvisioningDataToGooglePayBackendRequestTokenSetting): Indicates if tokenization will be
            attempted.

            * *1* - Tokenization will be attempted.
            * *0* - Tokenization will not be attempted.
    """

    card_setting: SendingProvisioningDataToGooglePayBackendRequestCardSetting
    card_token: str
    client_session_id: str
    integrator_id: str
    public_device_id: str
    public_wallet_id: str
    server_session_id: str
    token_setting: SendingProvisioningDataToGooglePayBackendRequestTokenSetting
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        card_setting = self.card_setting.value

        card_token = self.card_token

        client_session_id = self.client_session_id

        integrator_id = self.integrator_id

        public_device_id = self.public_device_id

        public_wallet_id = self.public_wallet_id

        server_session_id = self.server_session_id

        token_setting = self.token_setting.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "card_setting": card_setting,
                "card_token": card_token,
                "client_session_id": client_session_id,
                "integrator_id": integrator_id,
                "public_device_id": public_device_id,
                "public_wallet_id": public_wallet_id,
                "server_session_id": server_session_id,
                "token_setting": token_setting,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        card_setting = SendingProvisioningDataToGooglePayBackendRequestCardSetting(d.pop("card_setting"))

        card_token = d.pop("card_token")

        client_session_id = d.pop("client_session_id")

        integrator_id = d.pop("integrator_id")

        public_device_id = d.pop("public_device_id")

        public_wallet_id = d.pop("public_wallet_id")

        server_session_id = d.pop("server_session_id")

        token_setting = SendingProvisioningDataToGooglePayBackendRequestTokenSetting(d.pop("token_setting"))

        sending_provisioning_data_to_google_pay_backend_request = cls(
            card_setting=card_setting,
            card_token=card_token,
            client_session_id=client_session_id,
            integrator_id=integrator_id,
            public_device_id=public_device_id,
            public_wallet_id=public_wallet_id,
            server_session_id=server_session_id,
            token_setting=token_setting,
        )

        sending_provisioning_data_to_google_pay_backend_request.additional_properties = d
        return sending_provisioning_data_to_google_pay_backend_request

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
