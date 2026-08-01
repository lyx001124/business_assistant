# saleBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/sale-bulk-delete
Document type: ecommerce-business

saleBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes sales.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

saleBulkDelete( ids: [ID!]!): SaleBulkDelete

Details

type SaleBulkDelete { count: Int! discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of sale IDs to delete.

Type​

SaleBulkDelete
​

Deletes sales.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

Arguments
Type
