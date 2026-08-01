# voucherCataloguesAdd Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-catalogues-add
Document type: ecommerce-business

voucherCataloguesAdd Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Adds products, categories, collections to a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

voucherCataloguesAdd( id: ID! input: CatalogueInput!): VoucherAddCatalogues

Details

type VoucherAddCatalogues { voucher: Voucher discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

id
 ● 
ID!
​

ID of a voucher.

input
 ● 
CatalogueInput!
​

Fields required to modify catalogue IDs of voucher.

Type​

VoucherAddCatalogues
​

Adds products, categories, collections to a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

Arguments
Type
