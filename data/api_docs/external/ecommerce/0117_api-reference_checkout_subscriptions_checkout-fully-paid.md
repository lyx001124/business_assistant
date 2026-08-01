# checkoutFullyPaid Subscription | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/subscriptions/checkout-fully-paid
Document type: ecommerce-business

checkoutFullyPaid Subscription | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when checkout is fully-paid.

Added in Saleor 3.21
This API is currently in Feature Preview and can be subject to changes at later point.

checkoutFullyPaid( channels: [String!]): CheckoutFullyPaid

Details

type CheckoutFullyPaid implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App checkout: Checkout}

Arguments​

channels
 ● 
[String!]
​

List of channel slugs. The event will be sent only if the object belongs to one of the provided channels. If the channel slug list is empty, objects that belong to any channel will be sent. Maximally 500 items.

Type​

CheckoutFullyPaid
​

Event sent when a checkout was fully paid. A checkout is considered fully paid when its
chargeStatus
 is
FULL
 or
OVERCHARGED
. This event is not sent if payments are only authorized but not fully charged.

It is triggered only for checkouts whose payments are processed through the Transaction API.
Arguments
Type
