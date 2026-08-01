# CheckoutLinesDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-lines-delete
Document type: ecommerce-business

CheckoutLinesDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes checkout lines.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutLinesDelete { checkout: Checkout errors: [CheckoutError!]!}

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

Returned By​

checkoutLinesDelete
 mutation
Fields
Returned By
