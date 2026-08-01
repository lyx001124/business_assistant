# checkoutMetadataUpdated Subscription | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/subscriptions/checkout-metadata-updated
Document type: ecommerce-business

checkoutMetadataUpdated Subscription | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when checkout metadata is updated.

Added in Saleor 3.21
This API is currently in Feature Preview and can be subject to changes at later point.

checkoutMetadataUpdated( channels: [String!]): CheckoutMetadataUpdated

Details

type CheckoutMetadataUpdated implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App checkout: Checkout}

Arguments​

channels
 ● 
[String!]
​

List of channel slugs. The event will be sent only if the object belongs to one of the provided channels. If the channel slug list is empty, objects that belong to any channel will be sent. Maximally 500 items.

Type​

CheckoutMetadataUpdated
​

Event sent when checkout metadata is updated.
Arguments
Type
