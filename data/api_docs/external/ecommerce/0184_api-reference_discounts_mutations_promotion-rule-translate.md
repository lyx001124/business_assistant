# promotionRuleTranslate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-rule-translate
Document type: ecommerce-business

promotionRuleTranslate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates/updates translations for a promotion rule.

Requires the MANAGE_TRANSLATIONSpermission.

promotionRuleTranslate( id: ID! input: PromotionRuleTranslationInput! languageCode: LanguageCodeEnum!): PromotionRuleTranslate

Details

type PromotionRuleTranslate { errors: [TranslationError!]! promotionRule: PromotionRule}

Arguments​

id
 ● 
ID!
​

PromotionRule ID or PromotionRuleTranslatableContent ID.

input
 ● 
PromotionRuleTranslationInput!
​

Fields required to update promotion rule translations.

languageCode
 ● 
LanguageCodeEnum!
​

Translation language code.

Type​

PromotionRuleTranslate
​

Creates/updates translations for a promotion rule.

Requires the MANAGE_TRANSLATIONSpermission.
Arguments
Type
