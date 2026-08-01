# ChannelMetadataUpdated Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-metadata-updated
Document type: ecommerce-business

ChannelMetadataUpdated Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Event sent when channel metadata is updated.

type ChannelMetadataUpdated implements Event { issuedAt: DateTime version: String issuingPrincipal: IssuingPrincipal recipient: App channel: Channel}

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

channel
 ● 
Channel
​

The channel the event relates to.

Interfaces​

Event
​

Fields
Interfaces
