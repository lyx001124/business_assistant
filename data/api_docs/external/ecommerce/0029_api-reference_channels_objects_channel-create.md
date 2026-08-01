# ChannelCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-create
Document type: ecommerce-business

ChannelCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_CREATED (async): A channel was created.

type ChannelCreate { channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]! channel: Channel}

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

channelCreate
 mutation
Fields
Returned By
