# voucherUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-update
Document type: ecommerce-business

voucherUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

VOUCHER_CODES_CREATED (async): A voucher code was created.

voucherUpdate( id: ID! input: VoucherInput!): VoucherUpdate

Details

type VoucherUpdate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

Arguments​

id
 ● 
ID!
​

ID of a voucher to update.

input
 ● 
VoucherInput!
​

Fields required to update a voucher.

Type​

VoucherUpdate
​

Updates a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

VOUCHER_CODES_CREATED (async): A voucher code was created.

Arguments
Type
