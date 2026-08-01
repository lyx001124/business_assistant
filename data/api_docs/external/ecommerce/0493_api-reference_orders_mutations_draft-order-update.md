# draftOrderUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/draft-order-update
Document type: ecommerce-business

draftOrderUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates a draft order.

Requires the MANAGE_ORDERSpermission.

draftOrderUpdate( externalReference: String id: ID input: DraftOrderInput!): DraftOrderUpdate

Details

type DraftOrderUpdate { orderErrors: [OrderError!]! @deprecated errors: [OrderError!]! order: Order}

Arguments​

externalReference
 ● 
String
​

External ID of a draft order to update.

id
 ● 
ID
​

ID of a draft order to update.

input
 ● 
DraftOrderInput!
​

Fields required to update an order.

Type​

DraftOrderUpdate
​

Updates a draft order.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
