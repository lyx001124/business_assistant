# SaleCreated Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-created
Document type: ecommerce-business

SaleCreated Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when new sale is created.

DEPRECATED: this event will be removed. Use
PromotionCreated
 event instead.

type SaleCreated implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App sale(channel: String): Sale}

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

sale
 ● 
Sale
​

The sale the event relates to.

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
