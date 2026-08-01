# PromotionRuleUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule-update
Document type: ecommerce-business

PromotionRuleUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates an existing promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_UPDATED (async): A promotion rule was updated.

type PromotionRuleUpdate { errors: [PromotionRuleUpdateError!]! promotionRule: PromotionRule}

Fields​

errors
 ● 
[PromotionRuleUpdateError!]!
​

promotionRule
 ● 
PromotionRule
​

Returned By​

promotionRuleUpdate
 mutation
Fields
Returned By
