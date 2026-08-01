# PromotionCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-create
Document type: ecommerce-business

PromotionCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_CREATED (async): A promotion was created.

PROMOTION_STARTED (async): Optionally called if promotion was started.

type PromotionCreate { errors: [PromotionCreateError!]! promotion: Promotion}

Fields​

errors
 ● 
[PromotionCreateError!]!
​

promotion
 ● 
Promotion
​

Returned By​

promotionCreate
 mutation
Fields
Returned By
