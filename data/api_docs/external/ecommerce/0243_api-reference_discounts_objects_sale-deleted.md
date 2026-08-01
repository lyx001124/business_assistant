# SaleDeleted Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-deleted
Document type: ecommerce-business

SaleDeleted Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when sale is deleted.

DEPRECATED: this event will be removed. Use
PromotionDeleted
 event instead.

type SaleDeleted implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App sale(channel: String): Sale}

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
