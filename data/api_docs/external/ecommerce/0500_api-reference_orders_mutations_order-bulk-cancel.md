# orderBulkCancel Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/order-bulk-cancel
Document type: ecommerce-business

orderBulkCancel Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Cancels orders.

Requires the MANAGE_ORDERSpermission.

orderBulkCancel( ids: [ID!]!): OrderBulkCancel

Details

type OrderBulkCancel { count: Int! orderErrors: [OrderError!]! @deprecated errors: [OrderError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of orders IDs to cancel.

Type​

OrderBulkCancel
​

Cancels orders.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
