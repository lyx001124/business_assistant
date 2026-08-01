# channelDeactivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/mutations/channel-deactivate
Document type: ecommerce-business

channelDeactivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was deactivated.

channelDeactivate( id: ID!): ChannelDeactivate

Details

type ChannelDeactivate { channel: Channel channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]!}

Arguments​

id
 ● 
ID!
​

ID of the channel to deactivate.

Type​

ChannelDeactivate
​

Deactivate a channel.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_STATUS_CHANGED (async): A channel was deactivated.

Arguments
Type
