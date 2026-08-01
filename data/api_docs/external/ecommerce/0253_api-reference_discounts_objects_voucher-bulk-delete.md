# VoucherBulkDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-bulk-delete
Document type: ecommerce-business

VoucherBulkDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes vouchers.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

type VoucherBulkDelete { count: Int! discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

count
 ● 
Int!
​

Returns how many objects were affected.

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

voucherBulkDelete
 mutation
Fields
Returned By
