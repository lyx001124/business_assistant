# CheckoutLinesUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-lines-update
Document type: ecommerce-business

CheckoutLinesUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates checkout line in the existing checkout.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutLinesUpdate { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Fields​

checkout
 ● 
Checkout
​

An updated checkout.

errors
 ● 
[CheckoutError!]!
​

Show deprecatedHide deprecated

checkoutErrors
 ● 
[CheckoutError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

checkoutLinesUpdate
 mutation
Fields
Returned By
