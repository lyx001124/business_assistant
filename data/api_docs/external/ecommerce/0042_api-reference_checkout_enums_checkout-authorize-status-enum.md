# CheckoutAuthorizeStatusEnum Enum | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/enums/checkout-authorize-status-enum
Document type: ecommerce-business

CheckoutAuthorizeStatusEnum Enum | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Determine a current authorize status for checkout.

We treat the checkout as fully authorized when the sum of authorized and charged
funds cover the checkout.total.
We treat the checkout as partially authorized when the sum of authorized and charged
funds covers only part of the checkout.total
We treat the checkout as not authorized when the sum of authorized and charged funds
is 0.

NONE - the funds are not authorized
PARTIAL - the cover funds don't cover fully the checkout's total
FULL - the cover funds covers the checkout's total

Values​

NONE
​

PARTIAL
​

FULL
​

Member Of​

Checkout
 object ● 
CheckoutFilterInput
 input
Values
Member Of
