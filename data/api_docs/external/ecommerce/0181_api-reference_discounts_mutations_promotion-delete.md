# promotionDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-delete
Document type: ecommerce-business

promotionDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

promotionDelete( id: ID!): PromotionDelete

Details

type PromotionDelete { errors: [PromotionDeleteError!]! promotion: Promotion}

Arguments​

id
 ● 
ID!
​

The ID of the promotion to remove.

Type​

PromotionDelete
​

Deletes a promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_DELETED (async): A promotion was deleted.

Arguments
Type
