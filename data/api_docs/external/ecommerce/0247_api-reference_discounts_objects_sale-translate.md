# SaleTranslate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-translate
Document type: ecommerce-business

SaleTranslate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates/updates translations for a sale.

Requires the MANAGE_TRANSLATIONSpermission.

type SaleTranslate { translationErrors: [TranslationError!]! @deprecated errors: [TranslationError!]! sale: Sale}

Fields​

errors
 ● 
[TranslationError!]!
​

sale
 ● 
Sale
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

saleTranslate
 mutation
Fields
Returned By
