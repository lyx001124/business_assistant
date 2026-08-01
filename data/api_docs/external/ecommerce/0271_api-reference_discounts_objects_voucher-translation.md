# VoucherTranslation Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-translation
Document type: ecommerce-business

VoucherTranslation Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents voucher translations.

type VoucherTranslation implements Node { id: ID! language: LanguageDisplay! name: String translatableContent: VoucherTranslatableContent}

Fields​

id
 ● 
ID!
​

The ID of the voucher translation.

language
 ● 
LanguageDisplay!
​

Translation language.

name
 ● 
String
​

Translated voucher name.

translatableContent
 ● 
VoucherTranslatableContent
​

Represents the voucher fields to translate.

Interfaces​

Node
​

An object with an ID

Member Of​

Voucher
 object ● 
VoucherTranslatableContent
 object

Implemented By​

TranslationTypes
 union
Fields
Interfaces
Member Of
Implemented By
