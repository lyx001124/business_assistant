# CheckoutFullyPaid Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-fully-paid
Document type: ecommerce-business

CheckoutFullyPaid Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when a checkout was fully paid. A checkout is considered fully paid when its
chargeStatus
 is
FULL
 or
OVERCHARGED
. This event is not sent if payments are only authorized but not fully charged.

It is triggered only for checkouts whose payments are processed through the Transaction API.

type CheckoutFullyPaid implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App checkout: Checkout}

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

Interfaces​

Event
​

Returned By​

checkoutFullyPaid
 subscription
Fields
Interfaces
Returned By
