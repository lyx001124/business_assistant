# PromotionBulkDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-bulk-delete
Document type: ecommerce-business

PromotionBulkDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes promotions.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

type PromotionBulkDelete { count: Int! errors: [DiscountError!]!}

Fields​

count
 ● 
Int!
​

Returns how many objects were affected.

errors
 ● 
[DiscountError!]!
​

Returned By​

promotionBulkDelete
 mutation
Fields
Returned By
