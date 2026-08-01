# promotionRuleUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-rule-update
Document type: ecommerce-business

promotionRuleUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates an existing promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_UPDATED (async): A promotion rule was updated.

promotionRuleUpdate( id: ID! input: PromotionRuleUpdateInput!): PromotionRuleUpdate

Details

type PromotionRuleUpdate { errors: [PromotionRuleUpdateError!]! promotionRule: PromotionRule}

Arguments​

id
 ● 
ID!
​

ID of the promotion rule to update.

input
 ● 
PromotionRuleUpdateInput!
​

Fields required to create a promotion rule.

Type​

PromotionRuleUpdate
​

Updates an existing promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_UPDATED (async): A promotion rule was updated.

Arguments
Type
