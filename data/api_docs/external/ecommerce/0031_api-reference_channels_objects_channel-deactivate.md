# ChannelDeactivate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-deactivate
Document type: ecommerce-business

ChannelDeactivate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was deactivated.

type ChannelDeactivate { channel: Channel channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]!}

Fields​

channel
 ● 
Channel
​

Deactivated channel.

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

channelDeactivate
 mutation
Fields
Returned By
