# VoucherTranslate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-translate
Document type: ecommerce-business

VoucherTranslate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates/updates translations for a voucher.

Requires the MANAGE_TRANSLATIONSpermission.

type VoucherTranslate { translationErrors: [TranslationError!]! @deprecated errors: [TranslationError!]! voucher: Voucher}

Fields​

errors
 ● 
[TranslationError!]!
​

voucher
 ● 
Voucher
​

Show deprecatedHide deprecated

translationErrors
 ● 
[TranslationError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

voucherTranslate
 mutation
Fields
Returned By
