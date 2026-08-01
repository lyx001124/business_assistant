# SaleTranslation Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-translation
Document type: ecommerce-business

SaleTranslation Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents sale translations.

DEPRECATED: this type will be removed. Use
PromotionTranslation
 instead.

type SaleTranslation implements Node { id: ID! language: LanguageDisplay! name: String translatableContent: SaleTranslatableContent}

Fields​

id
 ● 
ID!
​

The ID of the sale translation.

language
 ● 
LanguageDisplay!
​

Translation language.

name
 ● 
String
​

Translated name of sale.

translatableContent
 ● 
SaleTranslatableContent
​

Represents the sale fields to translate.

Interfaces​

Node
​

An object with an ID

Member Of​

Sale
 object ● 
SaleTranslatableContent
 object

Implemented By​

TranslationTypes
 union
Fields
Interfaces
Member Of
Implemented By
