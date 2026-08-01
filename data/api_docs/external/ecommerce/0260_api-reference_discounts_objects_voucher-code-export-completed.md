# VoucherCodeExportCompleted Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-code-export-completed
Document type: ecommerce-business

VoucherCodeExportCompleted Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when voucher code export is completed.

Added in Saleor 3.18

type VoucherCodeExportCompleted implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App export: ExportFile}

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

export
 ● 
ExportFile
​

The export file for voucher codes.

Interfaces​

Event
​

Fields
Interfaces
