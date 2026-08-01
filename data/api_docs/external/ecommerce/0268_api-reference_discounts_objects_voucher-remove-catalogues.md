# VoucherRemoveCatalogues Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-remove-catalogues
Document type: ecommerce-business

VoucherRemoveCatalogues Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Removes products, categories, collections from a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

type VoucherRemoveCatalogues { voucher: Voucher discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

voucher
 ● 
Voucher
​

Voucher of which catalogue IDs will be modified.

errors
 ● 
[DiscountError!]!
​

Show deprecatedHide deprecated

discountErrors
 ● 
[DiscountError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

voucherCataloguesRemove
 mutation
Fields
Returned By
