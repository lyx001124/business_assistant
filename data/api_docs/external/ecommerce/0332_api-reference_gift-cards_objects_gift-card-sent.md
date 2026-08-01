# GiftCardSent Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-sent
Document type: ecommerce-business

GiftCardSent Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when gift card is e-mailed.

type GiftCardSent implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App giftCard: GiftCard channel: String sentToEmail: String}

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

giftCard
 ● 
GiftCard
​

The gift card the event relates to.

channel
 ● 
String
​

Slug of a channel for which this gift card email was sent.

sentToEmail
 ● 
String
​

E-mail address to which gift card was sent.

Interfaces​

Event
​

Fields
Interfaces
