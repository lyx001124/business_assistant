# SaleTranslatableContent Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-translatable-content
Document type: ecommerce-business

SaleTranslatableContent Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents sale's original translatable fields and related translations.

DEPRECATED: this type will be removed. Use
PromotionTranslatableContent
 instead.

type SaleTranslatableContent implements Node { id: ID! saleId: ID! name: String! translation(languageCode: LanguageCodeEnum!): SaleTranslation sale: Sale @deprecated}

Fields​

id
 ● 
ID!
​

The ID of the sale translatable content.

saleId
 ● 
ID!
​

The ID of the sale to translate.

name
 ● 
String!
​

Name of the sale to translate.

translation
 ● 
SaleTranslation
​

Returns translated sale fields for the given language code.

languageCode
 ● 
LanguageCodeEnum!
​

A language code to return the translation for sale.

Show deprecatedHide deprecated

sale
 ● 
Sale
​
DEPRECATED
Get model fields from the root level queries.
Sales allow creating discounts for categories, collections or products and are visible to all the customers.Requires the MANAGE_DISCOUNTSpermission.

Interfaces​

Node
​

An object with an ID

Member Of​

SaleTranslation
 object

Implemented By​

TranslatableItem
 union
Fields
Interfaces
Member Of
Implemented By
