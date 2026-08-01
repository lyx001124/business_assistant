# CheckoutCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-create
Document type: ecommerce-business

CheckoutCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Create a new checkout.

skipValidation
 field requires HANDLE_CHECKOUTS and AUTHENTICATED_APP permissions.

Triggers the following webhook events:

CHECKOUT_CREATED (async): A checkout was created.

type CheckoutCreate { created: Boolean @deprecated checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]! checkout: Checkout}

Fields​

errors
 ● 
[CheckoutError!]!
​

checkout
 ● 
Checkout
​

Show deprecatedHide deprecated

created
 ● 
Boolean
​
DEPRECATED
Always returns
true
.
Whether the checkout was created or the current active one was returned. Refer to checkoutLinesAdd and checkoutLinesUpdate to merge a cart with an active checkout.

checkoutErrors
 ● 
[CheckoutError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

checkoutCreate
 mutation
Fields
Returned By
