# voucherCataloguesRemove Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-catalogues-remove
Document type: ecommerce-business

voucherCataloguesRemove Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Removes products, categories, collections from a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

voucherCataloguesRemove( id: ID! input: CatalogueInput!): VoucherRemoveCatalogues

Details

type VoucherRemoveCatalogues { voucher: Voucher discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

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

VoucherRemoveCatalogues
​

Removes products, categories, collections from a voucher.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

Arguments
Type
