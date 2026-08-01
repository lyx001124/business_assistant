# VoucherCodeBulkDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-code-bulk-delete
Document type: ecommerce-business

VoucherCodeBulkDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes voucher codes.

Added in Saleor 3.18.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CODES_DELETED (async): A voucher codes were deleted.

type VoucherCodeBulkDelete { count: Int! errors: [VoucherCodeBulkDeleteError!]!}

Fields​

count
 ● 
Int!
​

Returns how many codes were deleted.

errors
 ● 
[VoucherCodeBulkDeleteError!]!
​

Returned By​

voucherCodeBulkDelete
 mutation
Fields
Returned By
