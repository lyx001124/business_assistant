# promotionRuleDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-rule-delete
Document type: ecommerce-business

promotionRuleDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_DELETED (async): A promotion rule was deleted.

promotionRuleDelete( id: ID!): PromotionRuleDelete

Details

type PromotionRuleDelete { errors: [PromotionRuleDeleteError!]! promotionRule: PromotionRule}

Arguments​

id
 ● 
ID!
​

The ID of the promotion to remove.

Type​

PromotionRuleDelete
​

Deletes a promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_DELETED (async): A promotion rule was deleted.

Arguments
Type
