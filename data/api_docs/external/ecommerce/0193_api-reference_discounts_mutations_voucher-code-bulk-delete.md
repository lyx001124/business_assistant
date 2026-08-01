# voucherCodeBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-code-bulk-delete
Document type: ecommerce-business

voucherCodeBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes voucher codes.

Added in Saleor 3.18.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CODES_DELETED (async): A voucher codes were deleted.

voucherCodeBulkDelete( ids: [ID!]!): VoucherCodeBulkDelete

Details

type VoucherCodeBulkDelete { count: Int! errors: [VoucherCodeBulkDeleteError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of voucher codes IDs to delete.

Type​

VoucherCodeBulkDelete
​

Deletes voucher codes.

Added in Saleor 3.18.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CODES_DELETED (async): A voucher codes were deleted.

Arguments
Type
