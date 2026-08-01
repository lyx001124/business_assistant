# PromotionRuleUpdated Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule-updated
Document type: ecommerce-business

PromotionRuleUpdated Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when new promotion rule is updated.

type PromotionRuleUpdated implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App promotionRule: PromotionRule}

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

promotionRule
 ● 
PromotionRule
​

The promotion rule the event relates to.

Interfaces​

Event
​

Fields
Interfaces
