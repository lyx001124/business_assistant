# PromotionRuleTranslation Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule-translation
Document type: ecommerce-business

PromotionRuleTranslation Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents promotion rule translations.

type PromotionRuleTranslation implements Node { id: ID! language: LanguageDisplay! name: String description: JSONString translatableContent: PromotionRuleTranslatableContent}

Fields​

id
 ● 
ID!
​

ID of the promotion rule translation.

language
 ● 
LanguageDisplay!
​

Translation language.

name
 ● 
String
​

Translated name of the promotion rule.

description
 ● 
JSONString
​

Translated description of the promotion rule.

Rich text format. For reference see https://editorjs.io/

translatableContent
 ● 
PromotionRuleTranslatableContent
​

Represents the promotion rule fields to translate.

Interfaces​

Node
​

An object with an ID

Member Of​

PromotionRule
 object ● 
PromotionRuleTranslatableContent
 object

Implemented By​

TranslationTypes
 union
Fields
Interfaces
Member Of
Implemented By
