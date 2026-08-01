# CheckoutLanguageCodeUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-language-code-update
Document type: ecommerce-business

CheckoutLanguageCodeUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates language code in the existing checkout.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutLanguageCodeUpdate { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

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

checkoutLanguageCodeUpdate
 mutation
Fields
Returned By
