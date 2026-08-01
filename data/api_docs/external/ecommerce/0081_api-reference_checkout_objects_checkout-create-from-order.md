# CheckoutCreateFromOrder Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-create-from-order
Document type: ecommerce-business

CheckoutCreateFromOrder Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new checkout from existing order.

type CheckoutCreateFromOrder { unavailableVariants: [CheckoutCreateFromOrderUnavailableVariant!] checkout: Checkout errors: [CheckoutCreateFromOrderError!]!}

Fields​

unavailableVariants
 ● 
[CheckoutCreateFromOrderUnavailableVariant!]
​

Variants that were not attached to the checkout.

checkout
 ● 
Checkout
​

Created checkout.

errors
 ● 
[CheckoutCreateFromOrderError!]!
​

Returned By​

checkoutCreateFromOrder
 mutation
Fields
Returned By
