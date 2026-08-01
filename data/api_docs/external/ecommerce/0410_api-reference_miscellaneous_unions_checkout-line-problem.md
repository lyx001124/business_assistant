# CheckoutLineProblem Union | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/unions/checkout-line-problem
Document type: ecommerce-business

CheckoutLineProblem Union | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents an problem in the checkout line.

union CheckoutLineProblem = | CheckoutLineProblemInsufficientStock | CheckoutLineProblemVariantNotAvailable

Possible types​

CheckoutLineProblemInsufficientStock
​

Indicates insufficient stock for a given checkout line.Placing the order will not be possible until solving this problem.

CheckoutLineProblemVariantNotAvailable
​

The variant assigned to the checkout line is not available.Placing the order will not be possible until solving this problem.

Member Of​

CheckoutLine
 object
Possible types
Member Of
