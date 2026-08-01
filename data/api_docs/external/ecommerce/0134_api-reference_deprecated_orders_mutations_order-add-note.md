# orderAddNote Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/mutations/order-add-note
Document type: ecommerce-business

orderAddNote Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
orderNoteAdd
 instead.

Adds note to the order.

Requires the MANAGE_ORDERSpermission.

orderAddNote( order: ID! input: OrderAddNoteInput!): OrderAddNote @deprecated

Details

type OrderAddNote { order: Order event: OrderEvent orderErrors: [OrderError!]! @deprecated errors: [OrderError!]!}

Arguments​

order
 ● 
ID!
​

ID of the order to add a note for.

input
 ● 
OrderAddNoteInput!
​

Fields required to create a note for the order.

Type​

OrderAddNote
​

Adds note to the order.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
