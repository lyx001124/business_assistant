# OrderAuthorizeStatusEnum Enum | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/enums/order-authorize-status-enum
Document type: ecommerce-business

OrderAuthorizeStatusEnum Enum | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Determine a current authorize status for order.

We treat the order as fully authorized when the sum of authorized and charged funds
cover the
order.total
-
order.totalGrantedRefund
.
We treat the order as partially authorized when the sum of authorized and charged
funds covers only part of the
order.total
-
order.totalGrantedRefund
.
We treat the order as not authorized when the sum of authorized and charged funds is
0.

NONE - the funds are not authorized
PARTIAL - the funds that are authorized and charged don't cover fully the

order.total
-
order.totalGrantedRefund

FULL - the funds that are authorized and charged fully cover the

order.total
-
order.totalGrantedRefund

Values​

NONE
​

PARTIAL
​

FULL
​

Member Of​

Order
 object ● 
OrderAuthorizeStatusEnumFilterInput
 input ● 
OrderFilterInput
 input
Values
Member Of
