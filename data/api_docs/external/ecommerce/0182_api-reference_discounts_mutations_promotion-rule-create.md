# promotionRuleCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-rule-create
Document type: ecommerce-business

promotionRuleCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_CREATED (async): A promotion rule was created.

promotionRuleCreate( input: PromotionRuleCreateInput!): PromotionRuleCreate

Details

type PromotionRuleCreate { errors: [PromotionRuleCreateError!]! promotionRule: PromotionRule}

Arguments​

input
 ● 
PromotionRuleCreateInput!
​

Fields required to create a promotion rule.

Type​

PromotionRuleCreate
​

Creates a new promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_CREATED (async): A promotion rule was created.

Arguments
Type
