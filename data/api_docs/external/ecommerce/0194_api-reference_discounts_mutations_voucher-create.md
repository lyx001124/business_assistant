# voucherCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-create
Document type: ecommerce-business

voucherCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CREATED (async): A voucher was created.

VOUCHER_CODES_CREATED (async): A voucher codes were created.

voucherCreate( input: VoucherInput!): VoucherCreate

Details

type VoucherCreate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! voucher: Voucher}

Arguments​

input
 ● 
VoucherInput!
​

Fields required to create a voucher.

Type​

VoucherCreate
​

Creates a new voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CREATED (async): A voucher was created.

VOUCHER_CODES_CREATED (async): A voucher codes were created.

Arguments
Type
