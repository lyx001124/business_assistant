# OrderDiscountCommonInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-discount-common-input
Document type: ecommerce-business

OrderDiscountCommonInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderDiscountCommonInput { valueType: DiscountValueTypeEnum! value: PositiveDecimal! reason: String}

Fields​

valueType
 ● 
DiscountValueTypeEnum!
​

Type of the discount: fixed or percent

value
 ● 
PositiveDecimal!
​

Value of the discount. Can store fixed value or percent value

reason
 ● 
String
​

Explanation for the applied discount.

Member Of​

OrderBulkCreateInput
 input ● 
orderDiscountAdd
 mutation ● 
orderDiscountUpdate
 mutation ● 
orderLineDiscountUpdate
 mutation
Fields
Member Of
