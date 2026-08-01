# VoucherDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-delete
Document type: ecommerce-business

VoucherDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

type VoucherDelete { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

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

voucherDelete
 mutation
Fields
Returned By
