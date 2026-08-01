# voucherTranslate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-translate
Document type: ecommerce-business

voucherTranslate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates/updates translations for a voucher.

Requires the MANAGE_TRANSLATIONSpermission.

voucherTranslate( id: ID! input: NameTranslationInput! languageCode: LanguageCodeEnum!): VoucherTranslate

Details

type VoucherTranslate { translationErrors: [TranslationError!]! @deprecated errors: [TranslationError!]! voucher: Voucher}

Arguments​

id
 ● 
ID!
​

Voucher ID or VoucherTranslatableContent ID.

input
 ● 
NameTranslationInput!
​

Fields required to update voucher translations.

languageCode
 ● 
LanguageCodeEnum!
​

Translation language code.

Type​

VoucherTranslate
​

Creates/updates translations for a voucher.

Requires the MANAGE_TRANSLATIONSpermission.
Arguments
Type
