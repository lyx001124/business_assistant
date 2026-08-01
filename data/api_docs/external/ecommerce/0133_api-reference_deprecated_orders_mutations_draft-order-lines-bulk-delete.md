# draftOrderLinesBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/mutations/draft-order-lines-bulk-delete
Document type: ecommerce-business

draftOrderLinesBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
No longer supported

Deletes order lines.

Requires the MANAGE_ORDERSpermission.

draftOrderLinesBulkDelete( ids: [ID!]!): DraftOrderLinesBulkDelete @deprecated

Details

type DraftOrderLinesBulkDelete { count: Int! orderErrors: [OrderError!]! @deprecated errors: [OrderError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of order lines IDs to delete.

Type​

DraftOrderLinesBulkDelete
​

Deletes order lines.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
