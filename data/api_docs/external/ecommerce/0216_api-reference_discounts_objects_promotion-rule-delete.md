# PromotionRuleDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule-delete
Document type: ecommerce-business

PromotionRuleDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_DELETED (async): A promotion rule was deleted.

type PromotionRuleDelete { errors: [PromotionRuleDeleteError!]! promotionRule: PromotionRule}

Fields​

errors
 ● 
[PromotionRuleDeleteError!]!
​

promotionRule
 ● 
PromotionRule
​

Returned By​

promotionRuleDelete
 mutation
Fields
Returned By
