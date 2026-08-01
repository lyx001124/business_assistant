# channelActivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/mutations/channel-activate
Document type: ecommerce-business

channelActivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was activated.

channelActivate( id: ID!): ChannelActivate

Details

type ChannelActivate { channel: Channel channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]!}

Arguments​

id
 ● 
ID!
​

ID of the channel to activate.

Type​

ChannelActivate
​

Activate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was activated.

Arguments
Type
