# checkoutFullyAuthorized Subscription | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/subscriptions/checkout-fully-authorized
Document type: ecommerce-business

checkoutFullyAuthorized Subscription | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when checkout is fully authorized.

Added in Saleor 3.21
This API is currently in Feature Preview and can be subject to changes at later point.

checkoutFullyAuthorized( channels: [String!]): CheckoutFullyAuthorized

Details

type CheckoutFullyAuthorized implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App checkout: Checkout}

Arguments​

channels
 ● 
[String!]
​

List of channel slugs. The event will be sent only if the object belongs to one of the provided channels. If the channel slug list is empty, objects that belong to any channel will be sent. Maximally 500 items.

Type​

CheckoutFullyAuthorized
​

Event sent when a checkout was fully authorized. A checkout is considered fully authorized when its
authorizeStatus
 is
FULL
.

It is triggered only for checkouts whose payments are processed through the Transaction API.
Arguments
Type
