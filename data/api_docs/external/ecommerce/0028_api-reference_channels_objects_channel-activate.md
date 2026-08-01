# ChannelActivate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-activate
Document type: ecommerce-business

ChannelActivate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was activated.

type ChannelActivate { channel: Channel channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]!}

Fields​

channel
 ● 
Channel
​

Activated channel.

errors
 ● 
[ChannelError!]!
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

channelActivate
 mutation
Fields
Returned By
