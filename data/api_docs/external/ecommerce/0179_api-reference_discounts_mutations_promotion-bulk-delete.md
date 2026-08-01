# promotionBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-bulk-delete
Document type: ecommerce-business

promotionBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes promotions.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

promotionBulkDelete( ids: [ID!]!): PromotionBulkDelete

Details

type PromotionBulkDelete { count: Int! errors: [DiscountError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of promotion IDs to delete.

Type​

PromotionBulkDelete
​

Deletes promotions.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

Arguments
Type
