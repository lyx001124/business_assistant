# PromotionDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-delete
Document type: ecommerce-business

PromotionDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

type PromotionDelete { errors: [PromotionDeleteError!]! promotion: Promotion}

Fields​

errors
 ● 
[PromotionDeleteError!]!
​

promotion
 ● 
Promotion
​

Returned By​

promotionDelete
 mutation
Fields
Returned By
