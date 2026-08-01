# CheckoutCustomerNoteUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-customer-note-update
Document type: ecommerce-business

CheckoutCustomerNoteUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates customer note in the existing checkout object.

Added in Saleor 3.21

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutCustomerNoteUpdate { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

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

checkoutCustomerNoteUpdate
 mutation
Fields
Returned By
