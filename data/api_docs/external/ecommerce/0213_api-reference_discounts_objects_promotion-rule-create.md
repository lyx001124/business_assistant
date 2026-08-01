# PromotionRuleCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule-create
Document type: ecommerce-business

PromotionRuleCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new promotion rule.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

PROMOTION_RULE_CREATED (async): A promotion rule was created.

type PromotionRuleCreate { errors: [PromotionRuleCreateError!]! promotionRule: PromotionRule}

Fields​

errors
 ● 
[PromotionRuleCreateError!]!
​

promotionRule
 ● 
PromotionRule
​

Returned By​

promotionRuleCreate
 mutation
Fields
Returned By
