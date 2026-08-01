# CheckoutCreateFromOrderUnavailableVariant Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-create-from-order-unavailable-variant
Document type: ecommerce-business

CheckoutCreateFromOrderUnavailableVariant Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type CheckoutCreateFromOrderUnavailableVariant { message: String! code: CheckoutCreateFromOrderUnavailableVariantErrorCode! variantId: ID! lineId: ID!}

Fields​

message
 ● 
String!
​

The error message.

code
 ● 
CheckoutCreateFromOrderUnavailableVariantErrorCode!
​

The error code.

variantId
 ● 
ID!
​

Variant ID that is unavailable.

lineId
 ● 
ID!
​

Order line ID that is unavailable.

Member Of​

CheckoutCreateFromOrder
 object
Fields
Member Of
