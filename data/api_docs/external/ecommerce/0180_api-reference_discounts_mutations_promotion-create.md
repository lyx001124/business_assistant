# promotionCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-create
Document type: ecommerce-business

promotionCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_CREATED (async): A promotion was created.

PROMOTION_STARTED (async): Optionally called if promotion was started.

promotionCreate( input: PromotionCreateInput!): PromotionCreate

Details

type PromotionCreate { errors: [PromotionCreateError!]! promotion: Promotion}

Arguments​

input
 ● 
PromotionCreateInput!
​

Fields requires to create a promotion.

Type​

PromotionCreate
​

Creates a new promotion.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_CREATED (async): A promotion was created.

PROMOTION_STARTED (async): Optionally called if promotion was started.

Arguments
Type
