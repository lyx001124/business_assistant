# VoucherCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-create
Document type: ecommerce-business

VoucherCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CREATED (async): A voucher was created.

VOUCHER_CODES_CREATED (async): A voucher codes were created.

type VoucherCreate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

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

voucherCreate
 mutation
Fields
Returned By
