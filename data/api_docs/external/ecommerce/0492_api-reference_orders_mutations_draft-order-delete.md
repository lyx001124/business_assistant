# draftOrderDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/draft-order-delete
Document type: ecommerce-business

draftOrderDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a draft order.

Requires the MANAGE_ORDERSpermission.

draftOrderDelete( externalReference: String id: ID): DraftOrderDelete

Details

type DraftOrderDelete { orderErrors: [OrderError!]! @deprecated errors: [OrderError!]! order: Order}

Arguments​

externalReference
 ● 
String
​

External ID of a product to delete.

id
 ● 
ID
​

ID of a product to delete.

Type​

DraftOrderDelete
​

Deletes a draft order.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
