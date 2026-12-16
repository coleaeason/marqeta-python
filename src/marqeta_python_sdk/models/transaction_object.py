from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.transaction_object_isa_indicator import TransactionObjectIsaIndicator
from ..models.transaction_object_polarity import TransactionObjectPolarity
from ..models.transaction_object_state import TransactionObjectState
from ..models.transaction_object_type import TransactionObjectType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_balance import AccountBalance
    from ..models.account_funding import AccountFunding
    from ..models.account_name_verification_model import AccountNameVerificationModel
    from ..models.account_owner_model import AccountOwnerModel
    from ..models.acquirer import Acquirer
    from ..models.address_verification_model import AddressVerificationModel
    from ..models.atc_information_model import ATCInformationModel
    from ..models.auto_reload_model import AutoReloadModel
    from ..models.bill_pay_response import BillPayResponse
    from ..models.business_metadata import BusinessMetadata
    from ..models.card_response import CardResponse
    from ..models.card_security_code_verification import CardSecurityCodeVerification
    from ..models.cardholder_authentication_data import CardholderAuthenticationData
    from ..models.cardholder_balance import CardholderBalance
    from ..models.cardholder_metadata import CardholderMetadata
    from ..models.cardholder_verification import CardholderVerification
    from ..models.cashloads_response_model import CashloadsResponseModel
    from ..models.chargeback_response import ChargebackResponse
    from ..models.currency_conversion import CurrencyConversion
    from ..models.deposit_deposit_response import DepositDepositResponse
    from ..models.digital_commerce_authentication_program import DigitalCommerceAuthenticationProgram
    from ..models.digital_service_provider import DigitalServiceProvider
    from ..models.digital_wallet_token import DigitalWalletToken
    from ..models.dispute_model import DisputeModel
    from ..models.fee import Fee
    from ..models.fee_transfer_response import FeeTransferResponse
    from ..models.fleet_data import FleetData
    from ..models.flex import Flex
    from ..models.fraud_view import FraudView
    from ..models.gpa_response import GpaResponse
    from ..models.gpa_returns import GpaReturns
    from ..models.installment_data import InstallmentData
    from ..models.merchant_response_model import MerchantResponseModel
    from ..models.network_fee_model import NetworkFeeModel
    from ..models.network_metadata import NetworkMetadata
    from ..models.original_credit import OriginalCredit
    from ..models.payment_facilitator_model import PaymentFacilitatorModel
    from ..models.peer_transfer_response import PeerTransferResponse
    from ..models.pos import Pos
    from ..models.preceding_transaction import PrecedingTransaction
    from ..models.program import Program
    from ..models.program_reserve_transaction_response import ProgramReserveTransactionResponse
    from ..models.program_transfer_response import ProgramTransferResponse
    from ..models.real_time_fee_group import RealTimeFeeGroup
    from ..models.response import Response
    from ..models.store_response_model import StoreResponseModel
    from ..models.strong_customer_authentication_model import StrongCustomerAuthenticationModel
    from ..models.transaction_card_acceptor import TransactionCardAcceptor
    from ..models.transaction_metadata import TransactionMetadata
    from ..models.transaction_object_transaction_attributes import TransactionObjectTransactionAttributes
    from ..models.transaction_object_velocity_control_balances import TransactionObjectVelocityControlBalances
    from ..models.user_card_holder_response import UserCardHolderResponse


T = TypeVar("T", bound="TransactionObject")


@_attrs_define
class TransactionObject:
    """Transactions are represented by the `transaction` object.
    The Marqeta platform creates a separate `transaction` object for each transaction message received from the card
    network.
    The attributes of a given `transaction` object depend on the transaction type.

    This section documents all fields that might be included in a `transaction` object.

    // This schema is used by InfoDev to generate API reference documentation.
    // File location in GitHub is: openapi/transactions/schemas/transaction_model.yaml

        Attributes:
            acting_user_token (str): Unique identifier of the user who conducted the transaction.
                This might be a child user configured to share its parent's account balance.
            amount (float): Amount of the transaction.
            state (TransactionObjectState): Current state of the transaction.
                For more information about the `state` field, see <</developer-guides/about-
                transactions#_the_transaction_lifecycle, The transaction lifecycle>>.
            token (str): Unique identifier of the transaction, formatted as a UUID.

                *NOTE:* For subsequent related transactions, this token value appears as the
                `preceding_related_transaction_token`.
            type_ (TransactionObjectType): Transaction event type.
                For more information about the `type` field, see <</core-api/event-types#_transaction_events, Transaction
                events>>.
            account_funding (AccountFunding | Unset): Contains details about account funding transactions.
                Account funding transactions move money into a cardholder's general purpose account (GPA).
            account_name_verification (AccountNameVerificationModel | Unset): Contains name verification data: the full name
                entered by the cardholder, name data held by the Marqeta platform, and an assertion by the Marqeta platform as
                to whether the two sets of data match.
            account_owner (AccountOwnerModel | Unset): Information about the owner of an account participating in an account
                funding or original credit transaction.
            accounts (list[AccountBalance] | Unset):
            acquirer (Acquirer | Unset): Contains information about the merchant's financial institution.
            acquirer_fee_amount (float | Unset): Indicates the amount of the acquirer fee.
                Account holders are sometimes charged an acquirer fee for card use at ATMs, fuel dispensers, and so on.
            acquirer_reference_data (str | Unset): Acquirer-assigned unique identifier of the transaction.
                Useful for settlement and reconciliation.
            acquirer_reference_id (str | Unset): Acquirer-assigned unique identifier of the transaction.
                Useful for settlement and reconciliation.
            address_verification (AddressVerificationModel | Unset): Contains address verification data consisting of
                address data entered by the cardholder, address data held by the Marqeta platform, and an assertion by the
                Marqeta platform as to whether the two sets of data match.
            advice_reason_code (str | Unset): Extended stand-in processing (STIP) reason code, as provided by the card
                network.
            advice_reason_details (str | Unset): Extended stand-in processing (STIP) reason details, as provided by the card
                network.
            amount_to_be_released (float | Unset): Amount of original authorization to be released.
                This field appears in final clearing transactions where the clearing amount is lower than the authorization
                amount.
            anticipated_amount (float | Unset): Anticipated amount of the transaction, as provided by the card network.
                This field applies to anticipated amount verification transactions (AAVTs).
            approval_code (str | Unset): Unique identifier assigned to an authorization, printed on the receipt at point of
                sale.
            atc_information (ATCInformationModel | Unset):
            authorization_expiration (datetime.datetime | Unset):
            auto_reload (AutoReloadModel | Unset): Contains information about an auto reload.
                See <</core-api/auto-reload, Auto Reloads>> for more information.

                Returned if an auto reload was executed.
            bank_transfer_token (str | Unset):
            batch_number (str | Unset): The batch number of the transaction.
            billpay (BillPayResponse | Unset):
            business (BusinessMetadata | Unset): Contains customer-provided information about the business that funded the
                transaction.
            business_token (str | Unset): Unique identifier of the business that owns the account that funded the
                transaction.
            card (CardResponse | Unset): Contains information about the card used in the transaction.
            card_acceptor (TransactionCardAcceptor | Unset): Contains information about the merchant.
            card_holder_model (UserCardHolderResponse | Unset): Contains information about a cardholder.
            card_product_token (str | Unset): Unique identifier of the card product.
            card_security_code_verification (CardSecurityCodeVerification | Unset): Contains information about a
                verification check performed on the card's security code.
            card_token (str | Unset): Unique identifier of the card.
                Useful when a single account holder has multiple cards.
            cardholder_authentication_data (CardholderAuthenticationData | Unset): Contains authentication data for 3D
                Secure and digital wallet token transactions:

                * `electronic_commerce_indicator` – The level of verification performed.
                * `verification_result` – The result of the verification.
                * `verification_value_created_by` – The transaction participant who determined the verification result.
                * `three_ds_message_version` – The 3D Secure message version used for authentication.
                * `authentication_method` – The 3D Secure authentication method.
                * `authentication_status` – The 3D Secure authentication status.
                * `acquirer_exemption` – Indicates a 3D Secure authentication exemption from the acquirer.
                * `issuer_exemption` – Indicates a 3D Secure authentication exemption from the issuer.
                * `cavv_authentication_amount` – CAVV authentication amount.
                * `raw_cavv_data` – Raw CAVV data provided by the card network.
            cardholder_impact (bool | Unset):
            cardholder_verification (CardholderVerification | Unset):
            cash_back_amount (float | Unset): Amount of cash back requested by the cardholder during the transaction.
                Included in the total transaction amount.
            cashloads_direct (CashloadsResponseModel | Unset):
            chargeback (ChargebackResponse | Unset): Contains the chargeback object associated with this transaction if a
                chargeback has been initiated.
            clearing_record_sequence_number (str | Unset): A sequence number that identifies a specific clearing message
                among multiple clearing messages for an authorization.
            created_time (datetime.datetime | Unset): Date and time when the Marqeta platform created the transaction entry,
                in UTC format.
                For example, when Marqeta processed the clearing record for a refund.
            currency_code (str | Unset): Currency type of the transaction.
            currency_conversion (CurrencyConversion | Unset): Contains information about currency conversion.
            deferred_settlement_days (str | Unset):
            digital_commerce_authentication_indicator (str | Unset): Visa Digital Commerce Authentication Program (VDCAP)
                indicator for U.S. domestic card-not-present transactions.
                Indicates the presence of key data elements, along with the eligible method used to share authentication data.

                * *02:* Visa Secure
                * *03:* Visa data only
                * *04:* Visa Payment Passkey with Visa Secure
                * *05:* Visa Payment Passkey with Visa Token Service
                * *06:* IDX 3rd party
                * *07:* Visa Token Service data only
            digital_commerce_authentication_program (DigitalCommerceAuthenticationProgram | Unset):
            digital_wallet_token (DigitalWalletToken | Unset): Contains information about the digital wallet that funded the
                transaction.

                Returned for all transactions funded by a digital wallet or related to digital wallet token provisioning.

                For more on digital wallets, see the <</core-api/digital-wallets-management, Digital Wallets Management>> API
                reference and <</developer-guides/digital-wallets-and-tokenization, Digital Wallets and Tokenization>> developer
                guide.
            digital_wallet_token_transaction_service_provider_info (DigitalServiceProvider | Unset):
            direct_deposit (DepositDepositResponse | Unset): Contains information about a direct deposit.
            dispute (DisputeModel | Unset): Contains information about a disputed transaction.
            duration (int | Unset): Duration of the transaction on Marqeta's servers, in milliseconds.
            enhanced_data_token (str | Unset): The enhanced commercial card data token for the transaction.
            estimated_authorization (bool | Unset): Indicates an estimated authorization.
                An estimated authorization allows the merchant to obtain an approval for funds before the cardholder has
                finalized exactly what goods or services will be purchased.
            fee (Fee | Unset): Contains details about the fee.
            fee_transfer (FeeTransferResponse | Unset): Contains information about a fee charge, including the amount,
                currency code, and user or business token.
            fees (list[NetworkFeeModel] | Unset): List of fees associated with the transaction.

                This array is returned if it exists in the resource.
            fleet_data (FleetData | Unset): Contains details about fleet program transactions.
            flex (Flex | Unset): Contains information about a Flexible Credential transaction.
            fraud (FraudView | Unset): Contains one or more fraud determinations by the card network that apply to either
                the transaction or the cardholder's account.
            from_account (str | Unset): Specifies the funding account type.
            from_account_token (str | Unset):
            gpa (CardholderBalance | Unset): Returns general purpose account (GPA) balances for a user or business.
            gpa_order (GpaResponse | Unset): Contains information about a GPA order, including fees, funding sources, and
                addresses.
                See <</core-api/gpa-orders, GPA Orders>> for more information.
            gpa_order_unload (GpaReturns | Unset): Contains information about a GPA unload order.
            identifier (str | Unset): Sequential identifier of the transaction.
            incremental_authorization_transaction_tokens (list[str] | Unset): An array of incremental authorization
                transaction tokens.
            installment_data (InstallmentData | Unset): Contains the installment plan identifier used by the Visa
                Transaction Matching Service for Issuers.
            interchange_rate_descriptor (str | Unset):
            is_final_clearing (bool | Unset): Indicates the final clearing event for an authorization.
                If the final cleared amount is lower than the authorized amount, you must release the hold on the funds per the
                value in the `amount_to_be_released` field.
            is_preauthorization (bool | Unset): Indicates if the transaction is a pre-authorization. Default: False.
            isa_indicator (TransactionObjectIsaIndicator | Unset): The international service assessment indicator indicates
                if an ISA fee is applicable to the transaction.
            issuer_interchange_amount (float | Unset): The amount of interchange charged by the card issuer.
            issuer_payment_node (str | Unset): Unique identifier of the Marqeta platform server that received the
                transaction from the card network.
            issuer_received_time (str | Unset): Date and time when the Marqeta platform received the transaction from the
                card network, in UTC.
            local_transaction_date (datetime.datetime | Unset): Indicates the local time of the transaction at the card
                acceptor's location.
                You can use this field to determine the correct time of the transaction when filing a dispute.
            merchant (MerchantResponseModel | Unset):
            merchant_initiated_original_trace_id (str | Unset): Unique network identification value formed by combining the
                6- to 9-character Mastercard Banknet Reference Number and the 4-digit settlement date for recurring payments and
                other merchant-initiated transactions.
            multi_clearing_sequence_count (str | Unset): If an authorization has multiple clearing transactions, this field
                displays their total number.
                For example, if an authorization has four clearing transactions, the sequence count is `04`.
            multi_clearing_sequence_number (str | Unset): If an authorization has multiple clearing transactions, this field
                displays the sequence number for the clearing transaction.
                For example, if this is the second clearing transaction of four, the sequence number is `02`.
            national_net_cpd_of_original (str | Unset):
            network (str | Unset): Indicates which card network was used to complete the transactions.
            network_metadata (NetworkMetadata | Unset): Contains network-related metadata for the transaction, including
                details about the card program and the card product.
                Returned if provided by the card network
            network_reference_id (str | Unset): Network-assigned unique identifier of the transaction.
                Useful for settlement and reconciliation.
            network_transaction_lifecycle_id (str | Unset): Transaction identifier, as provided by the card network.
                This identifier connects the original transaction to all subsequent activities throughout the transaction
                lifecycle.
            original_credit (OriginalCredit | Unset): Contains information about an original credit transaction (OCT), which
                enables the cardholder to receive funds on the specified card from an external source via the card network.
            original_network_transaction_lifecycle_id (str | Unset):
            original_transaction_token (str | Unset): Unique identifier of the original transaction in a series of related
                transactions.
            payment_facilitator (PaymentFacilitatorModel | Unset): Information about the payment facilitator of an account
                funding or original credit transaction.
            peer_transfer (PeerTransferResponse | Unset): Contains information about an intra-account transfer, including
                sender and recipient tokens, transfer amount, and currency code.
            polarity (TransactionObjectPolarity | Unset): Indicates whether the transaction is credit or debit.
            pos (Pos | Unset): Contains information about the point of sale, including details on how the card was
                presented.

                Returned if provided by the card network, and the request uses Transaction Model v2 of the Marqeta Core API.
                Not returned for Transaction Model v1 requests.
            preceding_related_transaction_token (str | Unset): Returned for final transaction types.

                Unique identifier of the preceding related transaction.
                Useful for identifying the transaction that preceded the current one.

                For example, `authorization`, a temporary transaction type, precedes and is completed by
                `authorization.clearing`, a final transaction type.
                In this case, the `authorization` token is returned with this field.
                For which transaction types are temporary or final, see <</core-api/event-types#_transaction_events, Transaction
                events in Event Types>>.
            preceding_transaction (PrecedingTransaction | Unset): Returned for `authorization.clearing` transaction types
                following a financial advice.

                Contains information about the preceding transaction.
            program (Program | Unset): Information about the program on the Marqeta platform.
            program_reserve_deposit_info (ProgramReserveTransactionResponse | Unset):
            program_transfer (ProgramTransferResponse | Unset): Contains information about a program transfer, which moves
                funds from an account holder's GPA to a program funding source.
            real_time_fee_group (RealTimeFeeGroup | Unset): Contains information about a real-time fee group.
            reconciliation_cycle (str | Unset):
            relay_resistance_protocol_result (str | Unset):
            request_amount (float | Unset): Merchant-requested amount, including any fees.
            response (Response | Unset): Response codes and memos for account name verification, address verification, card
                security verification, and transactions.
            settlement_date (datetime.datetime | Unset): Date and time when funds were moved for a transaction, in UTC.
                For example, in the case of a refund, when funds were credited to the cardholder.
            settlement_indicator (str | Unset): Indicates the settlement service used for the transaction.
            standin_approved_by (str | Unset): Indicates which party approved a transaction: the card network using stand-in
                processing, or Marqeta using Commando Mode.
                Returned only when a transaction is approved.
            standin_by (str | Unset): Indicates which party approved a transaction: the card network using stand-in
                processing, or Marqeta using Commando Mode.
            standin_reason (str | Unset): Indicates why the card network handled a transaction requiring stand-in
                processing.
            store (StoreResponseModel | Unset):
            strong_customer_authentication (StrongCustomerAuthenticationModel | Unset): Strong Customer Authentication
                information for contactless transactions
            sub_type (str | Unset):
            subnetwork (str | Unset): Indicates which subnetwork was used to complete the transaction.
                Possible values include the following:

                * *VISANET* – Used for VisaNet signature-based transactions.
                * *VISANETDEBIT* – Used for VisaNet Debit PIN-based transaction.
                * *VISAINTERLINK* – Used for Visa Interlink PIN-based transactions.
                * *VISAPLUS* – Used for ATM withdrawals on Visa.
                * *MAESTRO* – Used for PIN-based transactions on Mastercard.
                * *CIRRUS* – Used for ATM withdrawals on Mastercard.
                * *MASTERCARDDEBIT* – Used for signature-based transactions on Mastercard.
                * *GATEWAY_JIT* – Used for Gateway JIT Funding transactions.
                * *MANAGED_JIT* – Used for Managed JIT Funding transactions or for transactions that occur while Commando Mode
                is enabled.
            to_account (str | Unset): Specifies the receiving account type.
            transaction_attributes (TransactionObjectTransactionAttributes | Unset): Additional transaction attributes.
            transaction_metadata (TransactionMetadata | Unset): Contains merchant-provided metadata related to the
                transaction, including details about lodging- and transit-related purchases.

                May be returned if the request uses Transaction Model v2 of the Marqeta Core API.
                Not returned for Transaction Model v1 requests.
            user (CardholderMetadata | Unset): Contains customer-provided information about the cardholder that performed
                the transaction.
            user_token (str | Unset): Unique identifier of the user who owns the account that funded the transaction;
                subsequent related transactions retain the same `user_token`, even if the card used to complete the transaction
                moves to another user.
            user_transaction_time (datetime.datetime | Unset): Date and time when the user initiated the transaction, in
                UTC.
                For example, when a merchant performed the original authorization for a refund.
            vdcap_qualified (bool | Unset):
            velocity_control_balances (TransactionObjectVelocityControlBalances | Unset):
            visa_pop_code (str | Unset):
    """

    acting_user_token: str
    amount: float
    state: TransactionObjectState
    token: str
    type_: TransactionObjectType
    account_funding: AccountFunding | Unset = UNSET
    account_name_verification: AccountNameVerificationModel | Unset = UNSET
    account_owner: AccountOwnerModel | Unset = UNSET
    accounts: list[AccountBalance] | Unset = UNSET
    acquirer: Acquirer | Unset = UNSET
    acquirer_fee_amount: float | Unset = UNSET
    acquirer_reference_data: str | Unset = UNSET
    acquirer_reference_id: str | Unset = UNSET
    address_verification: AddressVerificationModel | Unset = UNSET
    advice_reason_code: str | Unset = UNSET
    advice_reason_details: str | Unset = UNSET
    amount_to_be_released: float | Unset = UNSET
    anticipated_amount: float | Unset = UNSET
    approval_code: str | Unset = UNSET
    atc_information: ATCInformationModel | Unset = UNSET
    authorization_expiration: datetime.datetime | Unset = UNSET
    auto_reload: AutoReloadModel | Unset = UNSET
    bank_transfer_token: str | Unset = UNSET
    batch_number: str | Unset = UNSET
    billpay: BillPayResponse | Unset = UNSET
    business: BusinessMetadata | Unset = UNSET
    business_token: str | Unset = UNSET
    card: CardResponse | Unset = UNSET
    card_acceptor: TransactionCardAcceptor | Unset = UNSET
    card_holder_model: UserCardHolderResponse | Unset = UNSET
    card_product_token: str | Unset = UNSET
    card_security_code_verification: CardSecurityCodeVerification | Unset = UNSET
    card_token: str | Unset = UNSET
    cardholder_authentication_data: CardholderAuthenticationData | Unset = UNSET
    cardholder_impact: bool | Unset = UNSET
    cardholder_verification: CardholderVerification | Unset = UNSET
    cash_back_amount: float | Unset = UNSET
    cashloads_direct: CashloadsResponseModel | Unset = UNSET
    chargeback: ChargebackResponse | Unset = UNSET
    clearing_record_sequence_number: str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    currency_code: str | Unset = UNSET
    currency_conversion: CurrencyConversion | Unset = UNSET
    deferred_settlement_days: str | Unset = UNSET
    digital_commerce_authentication_indicator: str | Unset = UNSET
    digital_commerce_authentication_program: DigitalCommerceAuthenticationProgram | Unset = UNSET
    digital_wallet_token: DigitalWalletToken | Unset = UNSET
    digital_wallet_token_transaction_service_provider_info: DigitalServiceProvider | Unset = UNSET
    direct_deposit: DepositDepositResponse | Unset = UNSET
    dispute: DisputeModel | Unset = UNSET
    duration: int | Unset = UNSET
    enhanced_data_token: str | Unset = UNSET
    estimated_authorization: bool | Unset = UNSET
    fee: Fee | Unset = UNSET
    fee_transfer: FeeTransferResponse | Unset = UNSET
    fees: list[NetworkFeeModel] | Unset = UNSET
    fleet_data: FleetData | Unset = UNSET
    flex: Flex | Unset = UNSET
    fraud: FraudView | Unset = UNSET
    from_account: str | Unset = UNSET
    from_account_token: str | Unset = UNSET
    gpa: CardholderBalance | Unset = UNSET
    gpa_order: GpaResponse | Unset = UNSET
    gpa_order_unload: GpaReturns | Unset = UNSET
    identifier: str | Unset = UNSET
    incremental_authorization_transaction_tokens: list[str] | Unset = UNSET
    installment_data: InstallmentData | Unset = UNSET
    interchange_rate_descriptor: str | Unset = UNSET
    is_final_clearing: bool | Unset = UNSET
    is_preauthorization: bool | Unset = False
    isa_indicator: TransactionObjectIsaIndicator | Unset = UNSET
    issuer_interchange_amount: float | Unset = UNSET
    issuer_payment_node: str | Unset = UNSET
    issuer_received_time: str | Unset = UNSET
    local_transaction_date: datetime.datetime | Unset = UNSET
    merchant: MerchantResponseModel | Unset = UNSET
    merchant_initiated_original_trace_id: str | Unset = UNSET
    multi_clearing_sequence_count: str | Unset = UNSET
    multi_clearing_sequence_number: str | Unset = UNSET
    national_net_cpd_of_original: str | Unset = UNSET
    network: str | Unset = UNSET
    network_metadata: NetworkMetadata | Unset = UNSET
    network_reference_id: str | Unset = UNSET
    network_transaction_lifecycle_id: str | Unset = UNSET
    original_credit: OriginalCredit | Unset = UNSET
    original_network_transaction_lifecycle_id: str | Unset = UNSET
    original_transaction_token: str | Unset = UNSET
    payment_facilitator: PaymentFacilitatorModel | Unset = UNSET
    peer_transfer: PeerTransferResponse | Unset = UNSET
    polarity: TransactionObjectPolarity | Unset = UNSET
    pos: Pos | Unset = UNSET
    preceding_related_transaction_token: str | Unset = UNSET
    preceding_transaction: PrecedingTransaction | Unset = UNSET
    program: Program | Unset = UNSET
    program_reserve_deposit_info: ProgramReserveTransactionResponse | Unset = UNSET
    program_transfer: ProgramTransferResponse | Unset = UNSET
    real_time_fee_group: RealTimeFeeGroup | Unset = UNSET
    reconciliation_cycle: str | Unset = UNSET
    relay_resistance_protocol_result: str | Unset = UNSET
    request_amount: float | Unset = UNSET
    response: Response | Unset = UNSET
    settlement_date: datetime.datetime | Unset = UNSET
    settlement_indicator: str | Unset = UNSET
    standin_approved_by: str | Unset = UNSET
    standin_by: str | Unset = UNSET
    standin_reason: str | Unset = UNSET
    store: StoreResponseModel | Unset = UNSET
    strong_customer_authentication: StrongCustomerAuthenticationModel | Unset = UNSET
    sub_type: str | Unset = UNSET
    subnetwork: str | Unset = UNSET
    to_account: str | Unset = UNSET
    transaction_attributes: TransactionObjectTransactionAttributes | Unset = UNSET
    transaction_metadata: TransactionMetadata | Unset = UNSET
    user: CardholderMetadata | Unset = UNSET
    user_token: str | Unset = UNSET
    user_transaction_time: datetime.datetime | Unset = UNSET
    vdcap_qualified: bool | Unset = UNSET
    velocity_control_balances: TransactionObjectVelocityControlBalances | Unset = UNSET
    visa_pop_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acting_user_token = self.acting_user_token

        amount = self.amount

        state = self.state.value

        token = self.token

        type_ = self.type_.value

        account_funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_funding, Unset):
            account_funding = self.account_funding.to_dict()

        account_name_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_name_verification, Unset):
            account_name_verification = self.account_name_verification.to_dict()

        account_owner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_owner, Unset):
            account_owner = self.account_owner.to_dict()

        accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item = accounts_item_data.to_dict()
                accounts.append(accounts_item)

        acquirer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acquirer, Unset):
            acquirer = self.acquirer.to_dict()

        acquirer_fee_amount = self.acquirer_fee_amount

        acquirer_reference_data = self.acquirer_reference_data

        acquirer_reference_id = self.acquirer_reference_id

        address_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address_verification, Unset):
            address_verification = self.address_verification.to_dict()

        advice_reason_code = self.advice_reason_code

        advice_reason_details = self.advice_reason_details

        amount_to_be_released = self.amount_to_be_released

        anticipated_amount = self.anticipated_amount

        approval_code = self.approval_code

        atc_information: dict[str, Any] | Unset = UNSET
        if not isinstance(self.atc_information, Unset):
            atc_information = self.atc_information.to_dict()

        authorization_expiration: str | Unset = UNSET
        if not isinstance(self.authorization_expiration, Unset):
            authorization_expiration = self.authorization_expiration.isoformat()

        auto_reload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_reload, Unset):
            auto_reload = self.auto_reload.to_dict()

        bank_transfer_token = self.bank_transfer_token

        batch_number = self.batch_number

        billpay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billpay, Unset):
            billpay = self.billpay.to_dict()

        business: dict[str, Any] | Unset = UNSET
        if not isinstance(self.business, Unset):
            business = self.business.to_dict()

        business_token = self.business_token

        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        card_acceptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_acceptor, Unset):
            card_acceptor = self.card_acceptor.to_dict()

        card_holder_model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_holder_model, Unset):
            card_holder_model = self.card_holder_model.to_dict()

        card_product_token = self.card_product_token

        card_security_code_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card_security_code_verification, Unset):
            card_security_code_verification = self.card_security_code_verification.to_dict()

        card_token = self.card_token

        cardholder_authentication_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cardholder_authentication_data, Unset):
            cardholder_authentication_data = self.cardholder_authentication_data.to_dict()

        cardholder_impact = self.cardholder_impact

        cardholder_verification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cardholder_verification, Unset):
            cardholder_verification = self.cardholder_verification.to_dict()

        cash_back_amount = self.cash_back_amount

        cashloads_direct: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cashloads_direct, Unset):
            cashloads_direct = self.cashloads_direct.to_dict()

        chargeback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chargeback, Unset):
            chargeback = self.chargeback.to_dict()

        clearing_record_sequence_number = self.clearing_record_sequence_number

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        currency_code = self.currency_code

        currency_conversion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.currency_conversion, Unset):
            currency_conversion = self.currency_conversion.to_dict()

        deferred_settlement_days = self.deferred_settlement_days

        digital_commerce_authentication_indicator = self.digital_commerce_authentication_indicator

        digital_commerce_authentication_program: dict[str, Any] | Unset = UNSET
        if not isinstance(self.digital_commerce_authentication_program, Unset):
            digital_commerce_authentication_program = self.digital_commerce_authentication_program.to_dict()

        digital_wallet_token: dict[str, Any] | Unset = UNSET
        if not isinstance(self.digital_wallet_token, Unset):
            digital_wallet_token = self.digital_wallet_token.to_dict()

        digital_wallet_token_transaction_service_provider_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.digital_wallet_token_transaction_service_provider_info, Unset):
            digital_wallet_token_transaction_service_provider_info = (
                self.digital_wallet_token_transaction_service_provider_info.to_dict()
            )

        direct_deposit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.direct_deposit, Unset):
            direct_deposit = self.direct_deposit.to_dict()

        dispute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dispute, Unset):
            dispute = self.dispute.to_dict()

        duration = self.duration

        enhanced_data_token = self.enhanced_data_token

        estimated_authorization = self.estimated_authorization

        fee: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee, Unset):
            fee = self.fee.to_dict()

        fee_transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fee_transfer, Unset):
            fee_transfer = self.fee_transfer.to_dict()

        fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = []
            for fees_item_data in self.fees:
                fees_item = fees_item_data.to_dict()
                fees.append(fees_item)

        fleet_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fleet_data, Unset):
            fleet_data = self.fleet_data.to_dict()

        flex: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flex, Unset):
            flex = self.flex.to_dict()

        fraud: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fraud, Unset):
            fraud = self.fraud.to_dict()

        from_account = self.from_account

        from_account_token = self.from_account_token

        gpa: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpa, Unset):
            gpa = self.gpa.to_dict()

        gpa_order: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpa_order, Unset):
            gpa_order = self.gpa_order.to_dict()

        gpa_order_unload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gpa_order_unload, Unset):
            gpa_order_unload = self.gpa_order_unload.to_dict()

        identifier = self.identifier

        incremental_authorization_transaction_tokens: list[str] | Unset = UNSET
        if not isinstance(self.incremental_authorization_transaction_tokens, Unset):
            incremental_authorization_transaction_tokens = self.incremental_authorization_transaction_tokens

        installment_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.installment_data, Unset):
            installment_data = self.installment_data.to_dict()

        interchange_rate_descriptor = self.interchange_rate_descriptor

        is_final_clearing = self.is_final_clearing

        is_preauthorization = self.is_preauthorization

        isa_indicator: str | Unset = UNSET
        if not isinstance(self.isa_indicator, Unset):
            isa_indicator = self.isa_indicator.value

        issuer_interchange_amount = self.issuer_interchange_amount

        issuer_payment_node = self.issuer_payment_node

        issuer_received_time = self.issuer_received_time

        local_transaction_date: str | Unset = UNSET
        if not isinstance(self.local_transaction_date, Unset):
            local_transaction_date = self.local_transaction_date.isoformat()

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        merchant_initiated_original_trace_id = self.merchant_initiated_original_trace_id

        multi_clearing_sequence_count = self.multi_clearing_sequence_count

        multi_clearing_sequence_number = self.multi_clearing_sequence_number

        national_net_cpd_of_original = self.national_net_cpd_of_original

        network = self.network

        network_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_metadata, Unset):
            network_metadata = self.network_metadata.to_dict()

        network_reference_id = self.network_reference_id

        network_transaction_lifecycle_id = self.network_transaction_lifecycle_id

        original_credit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.original_credit, Unset):
            original_credit = self.original_credit.to_dict()

        original_network_transaction_lifecycle_id = self.original_network_transaction_lifecycle_id

        original_transaction_token = self.original_transaction_token

        payment_facilitator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_facilitator, Unset):
            payment_facilitator = self.payment_facilitator.to_dict()

        peer_transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.peer_transfer, Unset):
            peer_transfer = self.peer_transfer.to_dict()

        polarity: str | Unset = UNSET
        if not isinstance(self.polarity, Unset):
            polarity = self.polarity.value

        pos: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pos, Unset):
            pos = self.pos.to_dict()

        preceding_related_transaction_token = self.preceding_related_transaction_token

        preceding_transaction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preceding_transaction, Unset):
            preceding_transaction = self.preceding_transaction.to_dict()

        program: dict[str, Any] | Unset = UNSET
        if not isinstance(self.program, Unset):
            program = self.program.to_dict()

        program_reserve_deposit_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.program_reserve_deposit_info, Unset):
            program_reserve_deposit_info = self.program_reserve_deposit_info.to_dict()

        program_transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.program_transfer, Unset):
            program_transfer = self.program_transfer.to_dict()

        real_time_fee_group: dict[str, Any] | Unset = UNSET
        if not isinstance(self.real_time_fee_group, Unset):
            real_time_fee_group = self.real_time_fee_group.to_dict()

        reconciliation_cycle = self.reconciliation_cycle

        relay_resistance_protocol_result = self.relay_resistance_protocol_result

        request_amount = self.request_amount

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()

        settlement_date: str | Unset = UNSET
        if not isinstance(self.settlement_date, Unset):
            settlement_date = self.settlement_date.isoformat()

        settlement_indicator = self.settlement_indicator

        standin_approved_by = self.standin_approved_by

        standin_by = self.standin_by

        standin_reason = self.standin_reason

        store: dict[str, Any] | Unset = UNSET
        if not isinstance(self.store, Unset):
            store = self.store.to_dict()

        strong_customer_authentication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.strong_customer_authentication, Unset):
            strong_customer_authentication = self.strong_customer_authentication.to_dict()

        sub_type = self.sub_type

        subnetwork = self.subnetwork

        to_account = self.to_account

        transaction_attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_attributes, Unset):
            transaction_attributes = self.transaction_attributes.to_dict()

        transaction_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transaction_metadata, Unset):
            transaction_metadata = self.transaction_metadata.to_dict()

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        user_token = self.user_token

        user_transaction_time: str | Unset = UNSET
        if not isinstance(self.user_transaction_time, Unset):
            user_transaction_time = self.user_transaction_time.isoformat()

        vdcap_qualified = self.vdcap_qualified

        velocity_control_balances: dict[str, Any] | Unset = UNSET
        if not isinstance(self.velocity_control_balances, Unset):
            velocity_control_balances = self.velocity_control_balances.to_dict()

        visa_pop_code = self.visa_pop_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "acting_user_token": acting_user_token,
                "amount": amount,
                "state": state,
                "token": token,
                "type": type_,
            }
        )
        if account_funding is not UNSET:
            field_dict["account_funding"] = account_funding
        if account_name_verification is not UNSET:
            field_dict["account_name_verification"] = account_name_verification
        if account_owner is not UNSET:
            field_dict["account_owner"] = account_owner
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if acquirer is not UNSET:
            field_dict["acquirer"] = acquirer
        if acquirer_fee_amount is not UNSET:
            field_dict["acquirer_fee_amount"] = acquirer_fee_amount
        if acquirer_reference_data is not UNSET:
            field_dict["acquirer_reference_data"] = acquirer_reference_data
        if acquirer_reference_id is not UNSET:
            field_dict["acquirer_reference_id"] = acquirer_reference_id
        if address_verification is not UNSET:
            field_dict["address_verification"] = address_verification
        if advice_reason_code is not UNSET:
            field_dict["advice_reason_code"] = advice_reason_code
        if advice_reason_details is not UNSET:
            field_dict["advice_reason_details"] = advice_reason_details
        if amount_to_be_released is not UNSET:
            field_dict["amount_to_be_released"] = amount_to_be_released
        if anticipated_amount is not UNSET:
            field_dict["anticipated_amount"] = anticipated_amount
        if approval_code is not UNSET:
            field_dict["approval_code"] = approval_code
        if atc_information is not UNSET:
            field_dict["atc_information"] = atc_information
        if authorization_expiration is not UNSET:
            field_dict["authorization_expiration"] = authorization_expiration
        if auto_reload is not UNSET:
            field_dict["auto_reload"] = auto_reload
        if bank_transfer_token is not UNSET:
            field_dict["bank_transfer_token"] = bank_transfer_token
        if batch_number is not UNSET:
            field_dict["batch_number"] = batch_number
        if billpay is not UNSET:
            field_dict["billpay"] = billpay
        if business is not UNSET:
            field_dict["business"] = business
        if business_token is not UNSET:
            field_dict["business_token"] = business_token
        if card is not UNSET:
            field_dict["card"] = card
        if card_acceptor is not UNSET:
            field_dict["card_acceptor"] = card_acceptor
        if card_holder_model is not UNSET:
            field_dict["card_holder_model"] = card_holder_model
        if card_product_token is not UNSET:
            field_dict["card_product_token"] = card_product_token
        if card_security_code_verification is not UNSET:
            field_dict["card_security_code_verification"] = card_security_code_verification
        if card_token is not UNSET:
            field_dict["card_token"] = card_token
        if cardholder_authentication_data is not UNSET:
            field_dict["cardholder_authentication_data"] = cardholder_authentication_data
        if cardholder_impact is not UNSET:
            field_dict["cardholder_impact"] = cardholder_impact
        if cardholder_verification is not UNSET:
            field_dict["cardholder_verification"] = cardholder_verification
        if cash_back_amount is not UNSET:
            field_dict["cash_back_amount"] = cash_back_amount
        if cashloads_direct is not UNSET:
            field_dict["cashloads_direct"] = cashloads_direct
        if chargeback is not UNSET:
            field_dict["chargeback"] = chargeback
        if clearing_record_sequence_number is not UNSET:
            field_dict["clearing_record_sequence_number"] = clearing_record_sequence_number
        if created_time is not UNSET:
            field_dict["created_time"] = created_time
        if currency_code is not UNSET:
            field_dict["currency_code"] = currency_code
        if currency_conversion is not UNSET:
            field_dict["currency_conversion"] = currency_conversion
        if deferred_settlement_days is not UNSET:
            field_dict["deferred_settlement_days"] = deferred_settlement_days
        if digital_commerce_authentication_indicator is not UNSET:
            field_dict["digital_commerce_authentication_indicator"] = digital_commerce_authentication_indicator
        if digital_commerce_authentication_program is not UNSET:
            field_dict["digital_commerce_authentication_program"] = digital_commerce_authentication_program
        if digital_wallet_token is not UNSET:
            field_dict["digital_wallet_token"] = digital_wallet_token
        if digital_wallet_token_transaction_service_provider_info is not UNSET:
            field_dict["digital_wallet_token_transaction_service_provider_info"] = (
                digital_wallet_token_transaction_service_provider_info
            )
        if direct_deposit is not UNSET:
            field_dict["direct_deposit"] = direct_deposit
        if dispute is not UNSET:
            field_dict["dispute"] = dispute
        if duration is not UNSET:
            field_dict["duration"] = duration
        if enhanced_data_token is not UNSET:
            field_dict["enhanced_data_token"] = enhanced_data_token
        if estimated_authorization is not UNSET:
            field_dict["estimated_authorization"] = estimated_authorization
        if fee is not UNSET:
            field_dict["fee"] = fee
        if fee_transfer is not UNSET:
            field_dict["fee_transfer"] = fee_transfer
        if fees is not UNSET:
            field_dict["fees"] = fees
        if fleet_data is not UNSET:
            field_dict["fleet_data"] = fleet_data
        if flex is not UNSET:
            field_dict["flex"] = flex
        if fraud is not UNSET:
            field_dict["fraud"] = fraud
        if from_account is not UNSET:
            field_dict["from_account"] = from_account
        if from_account_token is not UNSET:
            field_dict["from_account_token"] = from_account_token
        if gpa is not UNSET:
            field_dict["gpa"] = gpa
        if gpa_order is not UNSET:
            field_dict["gpa_order"] = gpa_order
        if gpa_order_unload is not UNSET:
            field_dict["gpa_order_unload"] = gpa_order_unload
        if identifier is not UNSET:
            field_dict["identifier"] = identifier
        if incremental_authorization_transaction_tokens is not UNSET:
            field_dict["incremental_authorization_transaction_tokens"] = incremental_authorization_transaction_tokens
        if installment_data is not UNSET:
            field_dict["installment_data"] = installment_data
        if interchange_rate_descriptor is not UNSET:
            field_dict["interchange_rate_descriptor"] = interchange_rate_descriptor
        if is_final_clearing is not UNSET:
            field_dict["is_final_clearing"] = is_final_clearing
        if is_preauthorization is not UNSET:
            field_dict["is_preauthorization"] = is_preauthorization
        if isa_indicator is not UNSET:
            field_dict["isaIndicator"] = isa_indicator
        if issuer_interchange_amount is not UNSET:
            field_dict["issuer_interchange_amount"] = issuer_interchange_amount
        if issuer_payment_node is not UNSET:
            field_dict["issuer_payment_node"] = issuer_payment_node
        if issuer_received_time is not UNSET:
            field_dict["issuer_received_time"] = issuer_received_time
        if local_transaction_date is not UNSET:
            field_dict["local_transaction_date"] = local_transaction_date
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if merchant_initiated_original_trace_id is not UNSET:
            field_dict["merchant_initiated_original_trace_id"] = merchant_initiated_original_trace_id
        if multi_clearing_sequence_count is not UNSET:
            field_dict["multi_clearing_sequence_count"] = multi_clearing_sequence_count
        if multi_clearing_sequence_number is not UNSET:
            field_dict["multi_clearing_sequence_number"] = multi_clearing_sequence_number
        if national_net_cpd_of_original is not UNSET:
            field_dict["national_net_cpd_of_original"] = national_net_cpd_of_original
        if network is not UNSET:
            field_dict["network"] = network
        if network_metadata is not UNSET:
            field_dict["network_metadata"] = network_metadata
        if network_reference_id is not UNSET:
            field_dict["network_reference_id"] = network_reference_id
        if network_transaction_lifecycle_id is not UNSET:
            field_dict["network_transaction_lifecycle_id"] = network_transaction_lifecycle_id
        if original_credit is not UNSET:
            field_dict["original_credit"] = original_credit
        if original_network_transaction_lifecycle_id is not UNSET:
            field_dict["original_network_transaction_lifecycle_id"] = original_network_transaction_lifecycle_id
        if original_transaction_token is not UNSET:
            field_dict["original_transaction_token"] = original_transaction_token
        if payment_facilitator is not UNSET:
            field_dict["payment_facilitator"] = payment_facilitator
        if peer_transfer is not UNSET:
            field_dict["peer_transfer"] = peer_transfer
        if polarity is not UNSET:
            field_dict["polarity"] = polarity
        if pos is not UNSET:
            field_dict["pos"] = pos
        if preceding_related_transaction_token is not UNSET:
            field_dict["preceding_related_transaction_token"] = preceding_related_transaction_token
        if preceding_transaction is not UNSET:
            field_dict["preceding_transaction"] = preceding_transaction
        if program is not UNSET:
            field_dict["program"] = program
        if program_reserve_deposit_info is not UNSET:
            field_dict["program_reserve_deposit_info"] = program_reserve_deposit_info
        if program_transfer is not UNSET:
            field_dict["program_transfer"] = program_transfer
        if real_time_fee_group is not UNSET:
            field_dict["real_time_fee_group"] = real_time_fee_group
        if reconciliation_cycle is not UNSET:
            field_dict["reconciliation_cycle"] = reconciliation_cycle
        if relay_resistance_protocol_result is not UNSET:
            field_dict["relay_resistance_protocol_result"] = relay_resistance_protocol_result
        if request_amount is not UNSET:
            field_dict["request_amount"] = request_amount
        if response is not UNSET:
            field_dict["response"] = response
        if settlement_date is not UNSET:
            field_dict["settlement_date"] = settlement_date
        if settlement_indicator is not UNSET:
            field_dict["settlement_indicator"] = settlement_indicator
        if standin_approved_by is not UNSET:
            field_dict["standin_approved_by"] = standin_approved_by
        if standin_by is not UNSET:
            field_dict["standin_by"] = standin_by
        if standin_reason is not UNSET:
            field_dict["standin_reason"] = standin_reason
        if store is not UNSET:
            field_dict["store"] = store
        if strong_customer_authentication is not UNSET:
            field_dict["strong_customer_authentication"] = strong_customer_authentication
        if sub_type is not UNSET:
            field_dict["sub_type"] = sub_type
        if subnetwork is not UNSET:
            field_dict["subnetwork"] = subnetwork
        if to_account is not UNSET:
            field_dict["to_account"] = to_account
        if transaction_attributes is not UNSET:
            field_dict["transaction_attributes"] = transaction_attributes
        if transaction_metadata is not UNSET:
            field_dict["transaction_metadata"] = transaction_metadata
        if user is not UNSET:
            field_dict["user"] = user
        if user_token is not UNSET:
            field_dict["user_token"] = user_token
        if user_transaction_time is not UNSET:
            field_dict["user_transaction_time"] = user_transaction_time
        if vdcap_qualified is not UNSET:
            field_dict["vdcap_qualified"] = vdcap_qualified
        if velocity_control_balances is not UNSET:
            field_dict["velocity_control_balances"] = velocity_control_balances
        if visa_pop_code is not UNSET:
            field_dict["visa_pop_code"] = visa_pop_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_balance import AccountBalance
        from ..models.account_funding import AccountFunding
        from ..models.account_name_verification_model import AccountNameVerificationModel
        from ..models.account_owner_model import AccountOwnerModel
        from ..models.acquirer import Acquirer
        from ..models.address_verification_model import AddressVerificationModel
        from ..models.atc_information_model import ATCInformationModel
        from ..models.auto_reload_model import AutoReloadModel
        from ..models.bill_pay_response import BillPayResponse
        from ..models.business_metadata import BusinessMetadata
        from ..models.card_response import CardResponse
        from ..models.card_security_code_verification import CardSecurityCodeVerification
        from ..models.cardholder_authentication_data import CardholderAuthenticationData
        from ..models.cardholder_balance import CardholderBalance
        from ..models.cardholder_metadata import CardholderMetadata
        from ..models.cardholder_verification import CardholderVerification
        from ..models.cashloads_response_model import CashloadsResponseModel
        from ..models.chargeback_response import ChargebackResponse
        from ..models.currency_conversion import CurrencyConversion
        from ..models.deposit_deposit_response import DepositDepositResponse
        from ..models.digital_commerce_authentication_program import DigitalCommerceAuthenticationProgram
        from ..models.digital_service_provider import DigitalServiceProvider
        from ..models.digital_wallet_token import DigitalWalletToken
        from ..models.dispute_model import DisputeModel
        from ..models.fee import Fee
        from ..models.fee_transfer_response import FeeTransferResponse
        from ..models.fleet_data import FleetData
        from ..models.flex import Flex
        from ..models.fraud_view import FraudView
        from ..models.gpa_response import GpaResponse
        from ..models.gpa_returns import GpaReturns
        from ..models.installment_data import InstallmentData
        from ..models.merchant_response_model import MerchantResponseModel
        from ..models.network_fee_model import NetworkFeeModel
        from ..models.network_metadata import NetworkMetadata
        from ..models.original_credit import OriginalCredit
        from ..models.payment_facilitator_model import PaymentFacilitatorModel
        from ..models.peer_transfer_response import PeerTransferResponse
        from ..models.pos import Pos
        from ..models.preceding_transaction import PrecedingTransaction
        from ..models.program import Program
        from ..models.program_reserve_transaction_response import ProgramReserveTransactionResponse
        from ..models.program_transfer_response import ProgramTransferResponse
        from ..models.real_time_fee_group import RealTimeFeeGroup
        from ..models.response import Response
        from ..models.store_response_model import StoreResponseModel
        from ..models.strong_customer_authentication_model import StrongCustomerAuthenticationModel
        from ..models.transaction_card_acceptor import TransactionCardAcceptor
        from ..models.transaction_metadata import TransactionMetadata
        from ..models.transaction_object_transaction_attributes import TransactionObjectTransactionAttributes
        from ..models.transaction_object_velocity_control_balances import TransactionObjectVelocityControlBalances
        from ..models.user_card_holder_response import UserCardHolderResponse

        d = dict(src_dict)
        acting_user_token = d.pop("acting_user_token")

        amount = d.pop("amount")

        state = TransactionObjectState(d.pop("state"))

        token = d.pop("token")

        type_ = TransactionObjectType(d.pop("type"))

        _account_funding = d.pop("account_funding", UNSET)
        account_funding: AccountFunding | Unset
        if isinstance(_account_funding, Unset):
            account_funding = UNSET
        else:
            account_funding = AccountFunding.from_dict(_account_funding)

        _account_name_verification = d.pop("account_name_verification", UNSET)
        account_name_verification: AccountNameVerificationModel | Unset
        if isinstance(_account_name_verification, Unset):
            account_name_verification = UNSET
        else:
            account_name_verification = AccountNameVerificationModel.from_dict(_account_name_verification)

        _account_owner = d.pop("account_owner", UNSET)
        account_owner: AccountOwnerModel | Unset
        if isinstance(_account_owner, Unset):
            account_owner = UNSET
        else:
            account_owner = AccountOwnerModel.from_dict(_account_owner)

        _accounts = d.pop("accounts", UNSET)
        accounts: list[AccountBalance] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                accounts_item = AccountBalance.from_dict(accounts_item_data)

                accounts.append(accounts_item)

        _acquirer = d.pop("acquirer", UNSET)
        acquirer: Acquirer | Unset
        if isinstance(_acquirer, Unset):
            acquirer = UNSET
        else:
            acquirer = Acquirer.from_dict(_acquirer)

        acquirer_fee_amount = d.pop("acquirer_fee_amount", UNSET)

        acquirer_reference_data = d.pop("acquirer_reference_data", UNSET)

        acquirer_reference_id = d.pop("acquirer_reference_id", UNSET)

        _address_verification = d.pop("address_verification", UNSET)
        address_verification: AddressVerificationModel | Unset
        if isinstance(_address_verification, Unset):
            address_verification = UNSET
        else:
            address_verification = AddressVerificationModel.from_dict(_address_verification)

        advice_reason_code = d.pop("advice_reason_code", UNSET)

        advice_reason_details = d.pop("advice_reason_details", UNSET)

        amount_to_be_released = d.pop("amount_to_be_released", UNSET)

        anticipated_amount = d.pop("anticipated_amount", UNSET)

        approval_code = d.pop("approval_code", UNSET)

        _atc_information = d.pop("atc_information", UNSET)
        atc_information: ATCInformationModel | Unset
        if isinstance(_atc_information, Unset):
            atc_information = UNSET
        else:
            atc_information = ATCInformationModel.from_dict(_atc_information)

        _authorization_expiration = d.pop("authorization_expiration", UNSET)
        authorization_expiration: datetime.datetime | Unset
        if isinstance(_authorization_expiration, Unset):
            authorization_expiration = UNSET
        else:
            authorization_expiration = datetime.datetime.fromisoformat(_authorization_expiration)

        _auto_reload = d.pop("auto_reload", UNSET)
        auto_reload: AutoReloadModel | Unset
        if isinstance(_auto_reload, Unset):
            auto_reload = UNSET
        else:
            auto_reload = AutoReloadModel.from_dict(_auto_reload)

        bank_transfer_token = d.pop("bank_transfer_token", UNSET)

        batch_number = d.pop("batch_number", UNSET)

        _billpay = d.pop("billpay", UNSET)
        billpay: BillPayResponse | Unset
        if isinstance(_billpay, Unset):
            billpay = UNSET
        else:
            billpay = BillPayResponse.from_dict(_billpay)

        _business = d.pop("business", UNSET)
        business: BusinessMetadata | Unset
        if isinstance(_business, Unset):
            business = UNSET
        else:
            business = BusinessMetadata.from_dict(_business)

        business_token = d.pop("business_token", UNSET)

        _card = d.pop("card", UNSET)
        card: CardResponse | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = CardResponse.from_dict(_card)

        _card_acceptor = d.pop("card_acceptor", UNSET)
        card_acceptor: TransactionCardAcceptor | Unset
        if isinstance(_card_acceptor, Unset):
            card_acceptor = UNSET
        else:
            card_acceptor = TransactionCardAcceptor.from_dict(_card_acceptor)

        _card_holder_model = d.pop("card_holder_model", UNSET)
        card_holder_model: UserCardHolderResponse | Unset
        if isinstance(_card_holder_model, Unset):
            card_holder_model = UNSET
        else:
            card_holder_model = UserCardHolderResponse.from_dict(_card_holder_model)

        card_product_token = d.pop("card_product_token", UNSET)

        _card_security_code_verification = d.pop("card_security_code_verification", UNSET)
        card_security_code_verification: CardSecurityCodeVerification | Unset
        if isinstance(_card_security_code_verification, Unset):
            card_security_code_verification = UNSET
        else:
            card_security_code_verification = CardSecurityCodeVerification.from_dict(_card_security_code_verification)

        card_token = d.pop("card_token", UNSET)

        _cardholder_authentication_data = d.pop("cardholder_authentication_data", UNSET)
        cardholder_authentication_data: CardholderAuthenticationData | Unset
        if isinstance(_cardholder_authentication_data, Unset):
            cardholder_authentication_data = UNSET
        else:
            cardholder_authentication_data = CardholderAuthenticationData.from_dict(_cardholder_authentication_data)

        cardholder_impact = d.pop("cardholder_impact", UNSET)

        _cardholder_verification = d.pop("cardholder_verification", UNSET)
        cardholder_verification: CardholderVerification | Unset
        if isinstance(_cardholder_verification, Unset):
            cardholder_verification = UNSET
        else:
            cardholder_verification = CardholderVerification.from_dict(_cardholder_verification)

        cash_back_amount = d.pop("cash_back_amount", UNSET)

        _cashloads_direct = d.pop("cashloads_direct", UNSET)
        cashloads_direct: CashloadsResponseModel | Unset
        if isinstance(_cashloads_direct, Unset):
            cashloads_direct = UNSET
        else:
            cashloads_direct = CashloadsResponseModel.from_dict(_cashloads_direct)

        _chargeback = d.pop("chargeback", UNSET)
        chargeback: ChargebackResponse | Unset
        if isinstance(_chargeback, Unset):
            chargeback = UNSET
        else:
            chargeback = ChargebackResponse.from_dict(_chargeback)

        clearing_record_sequence_number = d.pop("clearing_record_sequence_number", UNSET)

        _created_time = d.pop("created_time", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        currency_code = d.pop("currency_code", UNSET)

        _currency_conversion = d.pop("currency_conversion", UNSET)
        currency_conversion: CurrencyConversion | Unset
        if isinstance(_currency_conversion, Unset):
            currency_conversion = UNSET
        else:
            currency_conversion = CurrencyConversion.from_dict(_currency_conversion)

        deferred_settlement_days = d.pop("deferred_settlement_days", UNSET)

        digital_commerce_authentication_indicator = d.pop("digital_commerce_authentication_indicator", UNSET)

        _digital_commerce_authentication_program = d.pop("digital_commerce_authentication_program", UNSET)
        digital_commerce_authentication_program: DigitalCommerceAuthenticationProgram | Unset
        if isinstance(_digital_commerce_authentication_program, Unset):
            digital_commerce_authentication_program = UNSET
        else:
            digital_commerce_authentication_program = DigitalCommerceAuthenticationProgram.from_dict(
                _digital_commerce_authentication_program
            )

        _digital_wallet_token = d.pop("digital_wallet_token", UNSET)
        digital_wallet_token: DigitalWalletToken | Unset
        if isinstance(_digital_wallet_token, Unset):
            digital_wallet_token = UNSET
        else:
            digital_wallet_token = DigitalWalletToken.from_dict(_digital_wallet_token)

        _digital_wallet_token_transaction_service_provider_info = d.pop(
            "digital_wallet_token_transaction_service_provider_info", UNSET
        )
        digital_wallet_token_transaction_service_provider_info: DigitalServiceProvider | Unset
        if isinstance(_digital_wallet_token_transaction_service_provider_info, Unset):
            digital_wallet_token_transaction_service_provider_info = UNSET
        else:
            digital_wallet_token_transaction_service_provider_info = DigitalServiceProvider.from_dict(
                _digital_wallet_token_transaction_service_provider_info
            )

        _direct_deposit = d.pop("direct_deposit", UNSET)
        direct_deposit: DepositDepositResponse | Unset
        if isinstance(_direct_deposit, Unset):
            direct_deposit = UNSET
        else:
            direct_deposit = DepositDepositResponse.from_dict(_direct_deposit)

        _dispute = d.pop("dispute", UNSET)
        dispute: DisputeModel | Unset
        if isinstance(_dispute, Unset):
            dispute = UNSET
        else:
            dispute = DisputeModel.from_dict(_dispute)

        duration = d.pop("duration", UNSET)

        enhanced_data_token = d.pop("enhanced_data_token", UNSET)

        estimated_authorization = d.pop("estimated_authorization", UNSET)

        _fee = d.pop("fee", UNSET)
        fee: Fee | Unset
        if isinstance(_fee, Unset):
            fee = UNSET
        else:
            fee = Fee.from_dict(_fee)

        _fee_transfer = d.pop("fee_transfer", UNSET)
        fee_transfer: FeeTransferResponse | Unset
        if isinstance(_fee_transfer, Unset):
            fee_transfer = UNSET
        else:
            fee_transfer = FeeTransferResponse.from_dict(_fee_transfer)

        _fees = d.pop("fees", UNSET)
        fees: list[NetworkFeeModel] | Unset = UNSET
        if _fees is not UNSET:
            fees = []
            for fees_item_data in _fees:
                fees_item = NetworkFeeModel.from_dict(fees_item_data)

                fees.append(fees_item)

        _fleet_data = d.pop("fleet_data", UNSET)
        fleet_data: FleetData | Unset
        if isinstance(_fleet_data, Unset):
            fleet_data = UNSET
        else:
            fleet_data = FleetData.from_dict(_fleet_data)

        _flex = d.pop("flex", UNSET)
        flex: Flex | Unset
        if isinstance(_flex, Unset):
            flex = UNSET
        else:
            flex = Flex.from_dict(_flex)

        _fraud = d.pop("fraud", UNSET)
        fraud: FraudView | Unset
        if isinstance(_fraud, Unset):
            fraud = UNSET
        else:
            fraud = FraudView.from_dict(_fraud)

        from_account = d.pop("from_account", UNSET)

        from_account_token = d.pop("from_account_token", UNSET)

        _gpa = d.pop("gpa", UNSET)
        gpa: CardholderBalance | Unset
        if isinstance(_gpa, Unset):
            gpa = UNSET
        else:
            gpa = CardholderBalance.from_dict(_gpa)

        _gpa_order = d.pop("gpa_order", UNSET)
        gpa_order: GpaResponse | Unset
        if isinstance(_gpa_order, Unset):
            gpa_order = UNSET
        else:
            gpa_order = GpaResponse.from_dict(_gpa_order)

        _gpa_order_unload = d.pop("gpa_order_unload", UNSET)
        gpa_order_unload: GpaReturns | Unset
        if isinstance(_gpa_order_unload, Unset):
            gpa_order_unload = UNSET
        else:
            gpa_order_unload = GpaReturns.from_dict(_gpa_order_unload)

        identifier = d.pop("identifier", UNSET)

        incremental_authorization_transaction_tokens = cast(
            list[str], d.pop("incremental_authorization_transaction_tokens", UNSET)
        )

        _installment_data = d.pop("installment_data", UNSET)
        installment_data: InstallmentData | Unset
        if isinstance(_installment_data, Unset):
            installment_data = UNSET
        else:
            installment_data = InstallmentData.from_dict(_installment_data)

        interchange_rate_descriptor = d.pop("interchange_rate_descriptor", UNSET)

        is_final_clearing = d.pop("is_final_clearing", UNSET)

        is_preauthorization = d.pop("is_preauthorization", UNSET)

        _isa_indicator = d.pop("isaIndicator", UNSET)
        isa_indicator: TransactionObjectIsaIndicator | Unset
        if isinstance(_isa_indicator, Unset):
            isa_indicator = UNSET
        else:
            isa_indicator = TransactionObjectIsaIndicator(_isa_indicator)

        issuer_interchange_amount = d.pop("issuer_interchange_amount", UNSET)

        issuer_payment_node = d.pop("issuer_payment_node", UNSET)

        issuer_received_time = d.pop("issuer_received_time", UNSET)

        _local_transaction_date = d.pop("local_transaction_date", UNSET)
        local_transaction_date: datetime.datetime | Unset
        if isinstance(_local_transaction_date, Unset):
            local_transaction_date = UNSET
        else:
            local_transaction_date = datetime.datetime.fromisoformat(_local_transaction_date)

        _merchant = d.pop("merchant", UNSET)
        merchant: MerchantResponseModel | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = MerchantResponseModel.from_dict(_merchant)

        merchant_initiated_original_trace_id = d.pop("merchant_initiated_original_trace_id", UNSET)

        multi_clearing_sequence_count = d.pop("multi_clearing_sequence_count", UNSET)

        multi_clearing_sequence_number = d.pop("multi_clearing_sequence_number", UNSET)

        national_net_cpd_of_original = d.pop("national_net_cpd_of_original", UNSET)

        network = d.pop("network", UNSET)

        _network_metadata = d.pop("network_metadata", UNSET)
        network_metadata: NetworkMetadata | Unset
        if isinstance(_network_metadata, Unset):
            network_metadata = UNSET
        else:
            network_metadata = NetworkMetadata.from_dict(_network_metadata)

        network_reference_id = d.pop("network_reference_id", UNSET)

        network_transaction_lifecycle_id = d.pop("network_transaction_lifecycle_id", UNSET)

        _original_credit = d.pop("original_credit", UNSET)
        original_credit: OriginalCredit | Unset
        if isinstance(_original_credit, Unset):
            original_credit = UNSET
        else:
            original_credit = OriginalCredit.from_dict(_original_credit)

        original_network_transaction_lifecycle_id = d.pop("original_network_transaction_lifecycle_id", UNSET)

        original_transaction_token = d.pop("original_transaction_token", UNSET)

        _payment_facilitator = d.pop("payment_facilitator", UNSET)
        payment_facilitator: PaymentFacilitatorModel | Unset
        if isinstance(_payment_facilitator, Unset):
            payment_facilitator = UNSET
        else:
            payment_facilitator = PaymentFacilitatorModel.from_dict(_payment_facilitator)

        _peer_transfer = d.pop("peer_transfer", UNSET)
        peer_transfer: PeerTransferResponse | Unset
        if isinstance(_peer_transfer, Unset):
            peer_transfer = UNSET
        else:
            peer_transfer = PeerTransferResponse.from_dict(_peer_transfer)

        _polarity = d.pop("polarity", UNSET)
        polarity: TransactionObjectPolarity | Unset
        if isinstance(_polarity, Unset):
            polarity = UNSET
        else:
            polarity = TransactionObjectPolarity(_polarity)

        _pos = d.pop("pos", UNSET)
        pos: Pos | Unset
        if isinstance(_pos, Unset):
            pos = UNSET
        else:
            pos = Pos.from_dict(_pos)

        preceding_related_transaction_token = d.pop("preceding_related_transaction_token", UNSET)

        _preceding_transaction = d.pop("preceding_transaction", UNSET)
        preceding_transaction: PrecedingTransaction | Unset
        if isinstance(_preceding_transaction, Unset):
            preceding_transaction = UNSET
        else:
            preceding_transaction = PrecedingTransaction.from_dict(_preceding_transaction)

        _program = d.pop("program", UNSET)
        program: Program | Unset
        if isinstance(_program, Unset):
            program = UNSET
        else:
            program = Program.from_dict(_program)

        _program_reserve_deposit_info = d.pop("program_reserve_deposit_info", UNSET)
        program_reserve_deposit_info: ProgramReserveTransactionResponse | Unset
        if isinstance(_program_reserve_deposit_info, Unset):
            program_reserve_deposit_info = UNSET
        else:
            program_reserve_deposit_info = ProgramReserveTransactionResponse.from_dict(_program_reserve_deposit_info)

        _program_transfer = d.pop("program_transfer", UNSET)
        program_transfer: ProgramTransferResponse | Unset
        if isinstance(_program_transfer, Unset):
            program_transfer = UNSET
        else:
            program_transfer = ProgramTransferResponse.from_dict(_program_transfer)

        _real_time_fee_group = d.pop("real_time_fee_group", UNSET)
        real_time_fee_group: RealTimeFeeGroup | Unset
        if isinstance(_real_time_fee_group, Unset):
            real_time_fee_group = UNSET
        else:
            real_time_fee_group = RealTimeFeeGroup.from_dict(_real_time_fee_group)

        reconciliation_cycle = d.pop("reconciliation_cycle", UNSET)

        relay_resistance_protocol_result = d.pop("relay_resistance_protocol_result", UNSET)

        request_amount = d.pop("request_amount", UNSET)

        _response = d.pop("response", UNSET)
        response: Response | Unset
        if isinstance(_response, Unset):
            response = UNSET
        else:
            response = Response.from_dict(_response)

        _settlement_date = d.pop("settlement_date", UNSET)
        settlement_date: datetime.datetime | Unset
        if isinstance(_settlement_date, Unset):
            settlement_date = UNSET
        else:
            settlement_date = datetime.datetime.fromisoformat(_settlement_date)

        settlement_indicator = d.pop("settlement_indicator", UNSET)

        standin_approved_by = d.pop("standin_approved_by", UNSET)

        standin_by = d.pop("standin_by", UNSET)

        standin_reason = d.pop("standin_reason", UNSET)

        _store = d.pop("store", UNSET)
        store: StoreResponseModel | Unset
        if isinstance(_store, Unset):
            store = UNSET
        else:
            store = StoreResponseModel.from_dict(_store)

        _strong_customer_authentication = d.pop("strong_customer_authentication", UNSET)
        strong_customer_authentication: StrongCustomerAuthenticationModel | Unset
        if isinstance(_strong_customer_authentication, Unset):
            strong_customer_authentication = UNSET
        else:
            strong_customer_authentication = StrongCustomerAuthenticationModel.from_dict(
                _strong_customer_authentication
            )

        sub_type = d.pop("sub_type", UNSET)

        subnetwork = d.pop("subnetwork", UNSET)

        to_account = d.pop("to_account", UNSET)

        _transaction_attributes = d.pop("transaction_attributes", UNSET)
        transaction_attributes: TransactionObjectTransactionAttributes | Unset
        if isinstance(_transaction_attributes, Unset):
            transaction_attributes = UNSET
        else:
            transaction_attributes = TransactionObjectTransactionAttributes.from_dict(_transaction_attributes)

        _transaction_metadata = d.pop("transaction_metadata", UNSET)
        transaction_metadata: TransactionMetadata | Unset
        if isinstance(_transaction_metadata, Unset):
            transaction_metadata = UNSET
        else:
            transaction_metadata = TransactionMetadata.from_dict(_transaction_metadata)

        _user = d.pop("user", UNSET)
        user: CardholderMetadata | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = CardholderMetadata.from_dict(_user)

        user_token = d.pop("user_token", UNSET)

        _user_transaction_time = d.pop("user_transaction_time", UNSET)
        user_transaction_time: datetime.datetime | Unset
        if isinstance(_user_transaction_time, Unset):
            user_transaction_time = UNSET
        else:
            user_transaction_time = datetime.datetime.fromisoformat(_user_transaction_time)

        vdcap_qualified = d.pop("vdcap_qualified", UNSET)

        _velocity_control_balances = d.pop("velocity_control_balances", UNSET)
        velocity_control_balances: TransactionObjectVelocityControlBalances | Unset
        if isinstance(_velocity_control_balances, Unset):
            velocity_control_balances = UNSET
        else:
            velocity_control_balances = TransactionObjectVelocityControlBalances.from_dict(_velocity_control_balances)

        visa_pop_code = d.pop("visa_pop_code", UNSET)

        transaction_object = cls(
            acting_user_token=acting_user_token,
            amount=amount,
            state=state,
            token=token,
            type_=type_,
            account_funding=account_funding,
            account_name_verification=account_name_verification,
            account_owner=account_owner,
            accounts=accounts,
            acquirer=acquirer,
            acquirer_fee_amount=acquirer_fee_amount,
            acquirer_reference_data=acquirer_reference_data,
            acquirer_reference_id=acquirer_reference_id,
            address_verification=address_verification,
            advice_reason_code=advice_reason_code,
            advice_reason_details=advice_reason_details,
            amount_to_be_released=amount_to_be_released,
            anticipated_amount=anticipated_amount,
            approval_code=approval_code,
            atc_information=atc_information,
            authorization_expiration=authorization_expiration,
            auto_reload=auto_reload,
            bank_transfer_token=bank_transfer_token,
            batch_number=batch_number,
            billpay=billpay,
            business=business,
            business_token=business_token,
            card=card,
            card_acceptor=card_acceptor,
            card_holder_model=card_holder_model,
            card_product_token=card_product_token,
            card_security_code_verification=card_security_code_verification,
            card_token=card_token,
            cardholder_authentication_data=cardholder_authentication_data,
            cardholder_impact=cardholder_impact,
            cardholder_verification=cardholder_verification,
            cash_back_amount=cash_back_amount,
            cashloads_direct=cashloads_direct,
            chargeback=chargeback,
            clearing_record_sequence_number=clearing_record_sequence_number,
            created_time=created_time,
            currency_code=currency_code,
            currency_conversion=currency_conversion,
            deferred_settlement_days=deferred_settlement_days,
            digital_commerce_authentication_indicator=digital_commerce_authentication_indicator,
            digital_commerce_authentication_program=digital_commerce_authentication_program,
            digital_wallet_token=digital_wallet_token,
            digital_wallet_token_transaction_service_provider_info=digital_wallet_token_transaction_service_provider_info,
            direct_deposit=direct_deposit,
            dispute=dispute,
            duration=duration,
            enhanced_data_token=enhanced_data_token,
            estimated_authorization=estimated_authorization,
            fee=fee,
            fee_transfer=fee_transfer,
            fees=fees,
            fleet_data=fleet_data,
            flex=flex,
            fraud=fraud,
            from_account=from_account,
            from_account_token=from_account_token,
            gpa=gpa,
            gpa_order=gpa_order,
            gpa_order_unload=gpa_order_unload,
            identifier=identifier,
            incremental_authorization_transaction_tokens=incremental_authorization_transaction_tokens,
            installment_data=installment_data,
            interchange_rate_descriptor=interchange_rate_descriptor,
            is_final_clearing=is_final_clearing,
            is_preauthorization=is_preauthorization,
            isa_indicator=isa_indicator,
            issuer_interchange_amount=issuer_interchange_amount,
            issuer_payment_node=issuer_payment_node,
            issuer_received_time=issuer_received_time,
            local_transaction_date=local_transaction_date,
            merchant=merchant,
            merchant_initiated_original_trace_id=merchant_initiated_original_trace_id,
            multi_clearing_sequence_count=multi_clearing_sequence_count,
            multi_clearing_sequence_number=multi_clearing_sequence_number,
            national_net_cpd_of_original=national_net_cpd_of_original,
            network=network,
            network_metadata=network_metadata,
            network_reference_id=network_reference_id,
            network_transaction_lifecycle_id=network_transaction_lifecycle_id,
            original_credit=original_credit,
            original_network_transaction_lifecycle_id=original_network_transaction_lifecycle_id,
            original_transaction_token=original_transaction_token,
            payment_facilitator=payment_facilitator,
            peer_transfer=peer_transfer,
            polarity=polarity,
            pos=pos,
            preceding_related_transaction_token=preceding_related_transaction_token,
            preceding_transaction=preceding_transaction,
            program=program,
            program_reserve_deposit_info=program_reserve_deposit_info,
            program_transfer=program_transfer,
            real_time_fee_group=real_time_fee_group,
            reconciliation_cycle=reconciliation_cycle,
            relay_resistance_protocol_result=relay_resistance_protocol_result,
            request_amount=request_amount,
            response=response,
            settlement_date=settlement_date,
            settlement_indicator=settlement_indicator,
            standin_approved_by=standin_approved_by,
            standin_by=standin_by,
            standin_reason=standin_reason,
            store=store,
            strong_customer_authentication=strong_customer_authentication,
            sub_type=sub_type,
            subnetwork=subnetwork,
            to_account=to_account,
            transaction_attributes=transaction_attributes,
            transaction_metadata=transaction_metadata,
            user=user,
            user_token=user_token,
            user_transaction_time=user_transaction_time,
            vdcap_qualified=vdcap_qualified,
            velocity_control_balances=velocity_control_balances,
            visa_pop_code=visa_pop_code,
        )

        transaction_object.additional_properties = d
        return transaction_object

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
