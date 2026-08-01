# PromotionEnded Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-ended
Document type: ecommerce-business

PromotionEnded Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
The event informs about the end of the promotion.

type PromotionEnded implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App promotion: Promotion}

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

promotion
 ● 
Promotion
​

The promotion the event relates to.

Interfaces​

Event
​

Fields
Interfaces
