# draftOrderBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/draft-order-bulk-delete
Document type: ecommerce-business

draftOrderBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes draft orders.

Requires the MANAGE_ORDERSpermission.

draftOrderBulkDelete( ids: [ID!]!): DraftOrderBulkDelete

Details

type DraftOrderBulkDelete { count: Int! orderErrors: [OrderError!]! @deprecated errors: [OrderError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of draft order IDs to delete.

Type​

DraftOrderBulkDelete
​

Deletes draft orders.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
