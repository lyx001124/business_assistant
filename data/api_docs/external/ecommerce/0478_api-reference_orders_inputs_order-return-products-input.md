# OrderReturnProductsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-return-products-input
Document type: ecommerce-business

OrderReturnProductsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderReturnProductsInput { orderLines: [OrderReturnLineInput!] fulfillmentLines: [OrderReturnFulfillmentLineInput!] amountToRefund: PositiveDecimal includeShippingCosts: Boolean refund: Boolean}

Fields​

orderLines
 ● 
[OrderReturnLineInput!]
​

List of unfulfilled lines to return.

fulfillmentLines
 ● 
[OrderReturnFulfillmentLineInput!]
​

List of fulfilled lines to return.

amountToRefund
 ● 
PositiveDecimal
​

The total amount of refund when the value is provided manually.

includeShippingCosts
 ● 
Boolean
​

If true, Saleor will refund shipping costs. If amountToRefund is providedincludeShippingCosts will be ignored.

refund
 ● 
Boolean
​

If true, Saleor will call refund action for all lines.

Member Of​

orderFulfillmentReturnProducts
 mutation
Fields
Member Of
