# saleTranslate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-translate
Document type: ecommerce-business

saleTranslate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionTranslate
 mutation instead.

Creates/updates translations for a sale.

Requires the MANAGE_TRANSLATIONSpermission.

saleTranslate( id: ID! input: NameTranslationInput! languageCode: LanguageCodeEnum!): SaleTranslate @deprecated

Details

type SaleTranslate { translationErrors: [TranslationError!]! @deprecated errors: [TranslationError!]! sale: Sale}

Arguments​

id
 ● 
ID!
​

Sale ID or SaleTranslatableContent ID.

input
 ● 
NameTranslationInput!
​

Fields required to update sale translations.

languageCode
 ● 
LanguageCodeEnum!
​

Translation language code.

Type​

SaleTranslate
​

Creates/updates translations for a sale.

Requires the MANAGE_TRANSLATIONSpermission.
Arguments
Type
