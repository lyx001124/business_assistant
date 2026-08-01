# OrderFilterInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-filter-input
Document type: ecommerce-business

OrderFilterInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderFilterInput { paymentStatus: [PaymentChargeStatusEnum!] status: [OrderStatusFilter!] customer: String created: DateRangeInput search: String metadata: [MetadataFilter!] channels: [ID!] authorizeStatus: [OrderAuthorizeStatusEnum!] chargeStatus: [OrderChargeStatusEnum!] updatedAt: DateTimeRangeInput isClickAndCollect: Boolean isPreorder: Boolean ids: [ID!] checkoutTokens: [UUID!] giftCardUsed: Boolean giftCardBought: Boolean numbers: [String!] checkoutIds: [ID!]}

Fields​

paymentStatus
 ● 
[PaymentChargeStatusEnum!]
​

status
 ● 
[OrderStatusFilter!]
​

customer
 ● 
String
​

created
 ● 
DateRangeInput
​

search
 ● 
String
​

metadata
 ● 
[MetadataFilter!]
​

channels
 ● 
[ID!]
​

authorizeStatus
 ● 
[OrderAuthorizeStatusEnum!]
​

chargeStatus
 ● 
[OrderChargeStatusEnum!]
​

updatedAt
 ● 
DateTimeRangeInput
​

isClickAndCollect
 ● 
Boolean
​

isPreorder
 ● 
Boolean
​

ids
 ● 
[ID!]
​

checkoutTokens
 ● 
[UUID!]
​

giftCardUsed
 ● 
Boolean
​

giftCardBought
 ● 
Boolean
​

numbers
 ● 
[String!]
​

checkoutIds
 ● 
[ID!]
​

Member Of​

orders
 query
Fields
Member Of
