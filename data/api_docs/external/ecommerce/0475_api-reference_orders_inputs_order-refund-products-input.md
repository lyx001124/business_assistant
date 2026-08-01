# OrderRefundProductsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-refund-products-input
Document type: ecommerce-business

OrderRefundProductsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderRefundProductsInput { orderLines: [OrderRefundLineInput!] fulfillmentLines: [OrderRefundFulfillmentLineInput!] amountToRefund: PositiveDecimal includeShippingCosts: Boolean}

Fields​

orderLines
 ● 
[OrderRefundLineInput!]
​

List of unfulfilled lines to refund.

fulfillmentLines
 ● 
[OrderRefundFulfillmentLineInput!]
​

List of fulfilled lines to refund.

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

Member Of​

orderFulfillmentRefundProducts
 mutation
Fields
Member Of
