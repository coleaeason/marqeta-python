from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_config_response_model_custom_header import WebhookConfigResponseModelCustomHeader


T = TypeVar("T", bound="WebhookConfigResponseModel")


@_attrs_define
class WebhookConfigResponseModel:
    """Contains the configuration information for the webhook.

    Attributes:
        basic_auth_password (str): Password for accessing your webhook endpoint.
        basic_auth_username (str): Username for accessing your webhook endpoint.
        url (str): URL of your webhook endpoint.
        custom_header (WebhookConfigResponseModelCustomHeader | Unset): Custom headers to be passed along with the
            request.
        secret (str | Unset): Randomly chosen string used for implementing HMAC-SHA1 or HMAC-SHA256 depending on value
            in signature_algorithm.
            A signature provides an added layer of security by authenticating the message and validating message integrity.
            Using this functionality requires that your webhook endpoint verify the message signature.
            For information about implementing this functionality, see <</developer-guides/signature-verification, Signature
            Verification>>.
        signature_algorithm (str | Unset): The algorithm used for signature verification.
            A signature provides an added layer of security by authenticating the message and validating message integrity.
            Using this functionality requires that your webhook endpoint verify the message signature.
            For information about implementing this functionality, see <</developer-guides/signature-verification, Signature
            Verification>>.
        use_mtls (bool | Unset): Set to `true` to use use mutual transport layer security (mTLS) authentication for the
            webhook.

            mTLS authentication is in the beta testing phase, and is not yet generally available.
            Contact your Marqeta representative for more information about using mTLS authentication. Default: False.
    """

    basic_auth_password: str
    basic_auth_username: str
    url: str
    custom_header: WebhookConfigResponseModelCustomHeader | Unset = UNSET
    secret: str | Unset = UNSET
    signature_algorithm: str | Unset = UNSET
    use_mtls: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basic_auth_password = self.basic_auth_password

        basic_auth_username = self.basic_auth_username

        url = self.url

        custom_header: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_header, Unset):
            custom_header = self.custom_header.to_dict()

        secret = self.secret

        signature_algorithm = self.signature_algorithm

        use_mtls = self.use_mtls

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basic_auth_password": basic_auth_password,
                "basic_auth_username": basic_auth_username,
                "url": url,
            }
        )
        if custom_header is not UNSET:
            field_dict["custom_header"] = custom_header
        if secret is not UNSET:
            field_dict["secret"] = secret
        if signature_algorithm is not UNSET:
            field_dict["signature_algorithm"] = signature_algorithm
        if use_mtls is not UNSET:
            field_dict["use_mtls"] = use_mtls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_config_response_model_custom_header import WebhookConfigResponseModelCustomHeader

        d = dict(src_dict)
        basic_auth_password = d.pop("basic_auth_password")

        basic_auth_username = d.pop("basic_auth_username")

        url = d.pop("url")

        _custom_header = d.pop("custom_header", UNSET)
        custom_header: WebhookConfigResponseModelCustomHeader | Unset
        if isinstance(_custom_header, Unset):
            custom_header = UNSET
        else:
            custom_header = WebhookConfigResponseModelCustomHeader.from_dict(_custom_header)

        secret = d.pop("secret", UNSET)

        signature_algorithm = d.pop("signature_algorithm", UNSET)

        use_mtls = d.pop("use_mtls", UNSET)

        webhook_config_response_model = cls(
            basic_auth_password=basic_auth_password,
            basic_auth_username=basic_auth_username,
            url=url,
            custom_header=custom_header,
            secret=secret,
            signature_algorithm=signature_algorithm,
            use_mtls=use_mtls,
        )

        webhook_config_response_model.additional_properties = d
        return webhook_config_response_model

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
