# OrderBulkCreateFulfillmentLineInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-bulk-create-fulfillment-line-input
Document type: ecommerce-business

OrderBulkCreateFulfillmentLineInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderBulkCreateFulfillmentLineInput { variantId: ID variantSku: String variantExternalReference: String quantity: Int! warehouse: ID! orderLineIndex: Int!}

Fields​

variantId
 ● 
ID
​

The ID of the product variant.

variantSku
 ● 
String
​

The SKU of the product variant.

variantExternalReference
 ● 
String
​

The external ID of the product variant.

quantity
 ● 
Int!
​

The number of line items to be fulfilled from given warehouse.

warehouse
 ● 
ID!
​

ID of the warehouse from which the item will be fulfilled.

orderLineIndex
 ● 
Int!
​

0-based index of order line, which the fulfillment line refers to.

Member Of​

OrderBulkCreateFulfillmentInput
 input
Fields
Member Of
