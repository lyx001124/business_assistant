# CheckoutCustomerAttach Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-customer-attach
Document type: ecommerce-business

CheckoutCustomerAttach Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Sets the customer as the owner of the checkout.

Requires one of the following permissions: AUTHENTICATED_APPAUTHENTICATED_USER

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutCustomerAttach { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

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

checkoutCustomerAttach
 mutation
Fields
Returned By
