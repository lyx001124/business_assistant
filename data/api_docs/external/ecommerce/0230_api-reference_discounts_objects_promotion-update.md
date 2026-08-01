# PromotionUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-update
Document type: ecommerce-business

PromotionUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates an existing promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_UPDATED (async): A promotion was updated.

PROMOTION_STARTED (async): Optionally called if promotion was started.

PROMOTION_ENDED (async): Optionally called if promotion was ended.

type PromotionUpdate { errors: [PromotionUpdateError!]! promotion: Promotion}

Fields​

errors
 ● 
[PromotionUpdateError!]!
​

promotion
 ● 
Promotion
​

Returned By​

promotionUpdate
 mutation
Fields
Returned By
