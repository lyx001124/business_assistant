# voucherBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-bulk-delete
Document type: ecommerce-business

voucherBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes vouchers.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

voucherBulkDelete( ids: [ID!]!): VoucherBulkDelete

Details

type VoucherBulkDelete { count: Int! discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of voucher IDs to delete.

Type​

VoucherBulkDelete
​

Deletes vouchers.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

Arguments
Type
