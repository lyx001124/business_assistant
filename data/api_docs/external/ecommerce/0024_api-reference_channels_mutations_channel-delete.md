# channelDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/mutations/channel-delete
Document type: ecommerce-business

channelDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a channel. Orders associated with the deleted channel will be moved to the target channel. Checkouts, product availability, and pricing will be removed.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_DELETED (async): A channel was deleted.

channelDelete( id: ID! input: ChannelDeleteInput): ChannelDelete

Details

type ChannelDelete { channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]! channel: Channel}

Arguments​

id
 ● 
ID!
​

ID of a channel to delete.

input
 ● 
ChannelDeleteInput
​

Fields required to delete a channel.

Type​

ChannelDelete
​

Deletes a channel. Orders associated with the deleted channel will be moved to the target channel. Checkouts, product availability, and pricing will be removed.

Requires the MANAGE_CHANNELSpermission.

Triggers the following webhook events:

CHANNEL_DELETED (async): A channel was deleted.

Arguments
Type
