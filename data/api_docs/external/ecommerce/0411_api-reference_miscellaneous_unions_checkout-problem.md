# CheckoutProblem Union | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/unions/checkout-problem
Document type: ecommerce-business

CheckoutProblem Union | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents an problem in the checkout.

union CheckoutProblem = | CheckoutProblemDeliveryMethodStale | CheckoutProblemDeliveryMethodInvalid | CheckoutLineProblemInsufficientStock | CheckoutLineProblemVariantNotAvailable

Possible types​

CheckoutProblemDeliveryMethodStale
​

Indicates that the delivery methods are stale.

Added in Saleor 3.23

CheckoutProblemDeliveryMethodInvalid
​

Indicates that the selected delivery method is invalid.

Added in Saleor 3.23

CheckoutLineProblemInsufficientStock
​

Indicates insufficient stock for a given checkout line.Placing the order will not be possible until solving this problem.

CheckoutLineProblemVariantNotAvailable
​

The variant assigned to the checkout line is not available.Placing the order will not be possible until solving this problem.

Member Of​

Checkout
 object
Possible types
Member Of
