# CheckoutAddPromoCode Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-add-promo-code
Document type: ecommerce-business

CheckoutAddPromoCode Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Adds a gift card or a voucher to a checkout.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutAddPromoCode { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Fields​

checkout
 ● 
Checkout
​

The checkout with the added gift card or voucher.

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

checkoutAddPromoCode
 mutation
Fields
Returned By
