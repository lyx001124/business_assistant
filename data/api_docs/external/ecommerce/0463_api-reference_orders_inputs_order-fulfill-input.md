# OrderFulfillInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-fulfill-input
Document type: ecommerce-business

OrderFulfillInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderFulfillInput { lines: [OrderFulfillLineInput!]! notifyCustomer: Boolean allowStockToBeExceeded: Boolean trackingNumber: String}

Fields​

lines
 ● 
[OrderFulfillLineInput!]!
​

List of items informing how to fulfill the order.

notifyCustomer
 ● 
Boolean
​

If true, send an email notification to the customer.

allowStockToBeExceeded
 ● 
Boolean
​

If true, then allow proceed fulfillment when stock is exceeded.

trackingNumber
 ● 
String
​

Fulfillment tracking number.

Member Of​

orderFulfill
 mutation
Fields
Member Of
