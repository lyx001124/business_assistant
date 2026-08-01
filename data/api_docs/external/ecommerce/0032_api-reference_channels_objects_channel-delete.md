# ChannelDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-delete
Document type: ecommerce-business

ChannelDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a channel. Orders associated with the deleted channel will be moved to the target channel. Checkouts, product availability, and pricing will be removed.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_DELETED (async): A channel was deleted.

type ChannelDelete { channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]! channel: Channel}

Fields​

errors
 ● 
[ChannelError!]!
​

channel
 ● 
Channel
​

Show deprecatedHide deprecated

channelErrors
 ● 
[ChannelError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

channelDelete
 mutation
Fields
Returned By
