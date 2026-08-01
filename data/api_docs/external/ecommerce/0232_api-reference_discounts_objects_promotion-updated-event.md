# PromotionUpdatedEvent Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-updated-event
Document type: ecommerce-business

PromotionUpdatedEvent Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
History log of the promotion updated event.

type PromotionUpdatedEvent implements Node, PromotionEventInterface { id: ID! date: DateTime! type: PromotionEventsEnum! createdBy: UserOrApp}

Fields​

id
 ● 
ID!
​

date
 ● 
DateTime!
​

Date when event happened.

type
 ● 
PromotionEventsEnum!
​

Promotion event type.

createdBy
 ● 
UserOrApp
​

User or App that created the promotion event.

Requires one of the following permissions: MANAGE_STAFFMANAGE_APPSOWNER

Interfaces​

Node
​

An object with an ID

PromotionEventInterface
​

Implemented By​

PromotionEvent
 union
Fields
Interfaces
Implemented By
