# GiftCardExportCompleted Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-export-completed
Document type: ecommerce-business

GiftCardExportCompleted Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when gift card export is completed.

type GiftCardExportCompleted implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App export: ExportFile}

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

The export file for gift cards.

Interfaces​

Event
​

Fields
Interfaces
