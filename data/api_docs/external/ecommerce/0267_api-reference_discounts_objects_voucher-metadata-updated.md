# VoucherMetadataUpdated Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-metadata-updated
Document type: ecommerce-business

VoucherMetadataUpdated Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when voucher metadata is updated.

type VoucherMetadataUpdated implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App voucher(channel: String): Voucher}

Fields​

issuedAt
 ● 
DateTime
​

Time of the event.

version
 ● 
String
​

Saleor version that triggered the event.

issuingPrincipal
 ● 
IssuingPrincipal
​

The user or application that triggered the event.

recipient
 ● 
App
​

The application receiving the webhook.

voucher
 ● 
Voucher
​

The voucher the event relates to.

channel
 ● 
String
​

Slug of a channel for which the data should be returned.

Interfaces​

Event
​

Fields
Interfaces
