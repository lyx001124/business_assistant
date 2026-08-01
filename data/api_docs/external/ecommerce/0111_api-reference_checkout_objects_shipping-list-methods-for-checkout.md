# ShippingListMethodsForCheckout Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/shipping-list-methods-for-checkout
Document type: ecommerce-business

ShippingListMethodsForCheckout Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
List shipping methods for checkout.

type ShippingListMethodsForCheckout implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App checkout: Checkout shippingMethods: [ShippingMethod!]}

Fields​

issuedAt
 ● 
DateTime
​

Time of the event.

version
 ● 
String
​

Saleor version that triggered the event.

issuingPrincipal
 ● 
IssuingPrincipal
​

The user or application that triggered the event.

recipient
 ● 
App
​

The application receiving the webhook.

checkout
 ● 
Checkout
​

The checkout the event relates to.

shippingMethods
 ● 
[ShippingMethod!]
​

Shipping methods that can be used with this checkout.

Interfaces​

Event
​

Fields
Interfaces
