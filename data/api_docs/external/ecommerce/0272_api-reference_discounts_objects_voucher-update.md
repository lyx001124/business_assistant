# VoucherUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-update
Document type: ecommerce-business

VoucherUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

VOUCHER_CODES_CREATED (async): A voucher code was created.

type VoucherUpdate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

Fields​

errors
 ● 
[DiscountError!]!
​

voucher
 ● 
Voucher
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

voucherUpdate
 mutation
Fields
Returned By
