# voucherDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-delete
Document type: ecommerce-business

voucherDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

voucherDelete( id: ID!): VoucherDelete

Details

type VoucherDelete { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

Arguments​

id
 ● 
ID!
​

ID of a voucher to delete.

Type​

VoucherDelete
​

Deletes a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_DELETED (async): A voucher was deleted.

Arguments
Type
