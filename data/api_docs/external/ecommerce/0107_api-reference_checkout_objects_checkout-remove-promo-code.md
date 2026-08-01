# CheckoutRemovePromoCode Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-remove-promo-code
Document type: ecommerce-business

CheckoutRemovePromoCode Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Remove a gift card or a voucher from a checkout.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutRemovePromoCode { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Fields​

checkout
 ● 
Checkout
​

The checkout with the removed gift card or voucher.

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

checkoutRemovePromoCode
 mutation
Fields
Returned By
