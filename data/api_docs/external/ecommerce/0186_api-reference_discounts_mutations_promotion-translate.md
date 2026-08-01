# promotionTranslate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/promotion-translate
Document type: ecommerce-business

promotionTranslate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates/updates translations for a promotion.

Requires the MANAGE_TRANSLATIONSpermission.

promotionTranslate( id: ID! input: PromotionTranslationInput! languageCode: LanguageCodeEnum!): PromotionTranslate

Details

type PromotionTranslate { errors: [TranslationError!]! promotion: Promotion}

Arguments​

id
 ● 
ID!
​

Promotion ID or PromotionTranslatableContent ID.

input
 ● 
PromotionTranslationInput!
​

Fields required to update promotion translations.

languageCode
 ● 
LanguageCodeEnum!
​

Translation language code.

Type​

PromotionTranslate
​

Creates/updates translations for a promotion.

Requires the MANAGE_TRANSLATIONSpermission.
Arguments
Type
