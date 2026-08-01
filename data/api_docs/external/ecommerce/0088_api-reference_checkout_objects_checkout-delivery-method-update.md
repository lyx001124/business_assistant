# CheckoutDeliveryMethodUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-delivery-method-update
Document type: ecommerce-business

CheckoutDeliveryMethodUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates the delivery method (shipping method or pick up point) of the checkout. Updates the checkout shipping_address for click and collect delivery for a warehouse address.

Triggers the following webhook events:

SHIPPING_LIST_METHODS_FOR_CHECKOUT (sync): Triggered when updating the checkout delivery method with the external one.

CHECKOUT_FILTER_SHIPPING_METHODS (sync): Optionally triggered when cached filtered shipping methods are invalid.

CHECKOUT_UPDATED (async): A checkout was updated.

type CheckoutDeliveryMethodUpdate { checkout: Checkout errors: [CheckoutError!]!}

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

checkoutDeliveryMethodUpdate
 mutation
Fields
Returned By
