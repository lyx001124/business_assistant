# channelReorderWarehouses Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/mutations/channel-reorder-warehouses
Document type: ecommerce-business

channelReorderWarehouses Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Reorder the warehouses of a channel.

Requires the MANAGE_CHANNELSpermission.

channelReorderWarehouses( channelId: ID! moves: [ReorderInput!]!): ChannelReorderWarehouses

Details

type ChannelReorderWarehouses { channel: Channel errors: [ChannelError!]!}

Arguments​

channelId
 ● 
ID!
​

ID of a channel.

moves
 ● 
[ReorderInput!]!
​

The list of reordering operations for the given channel warehouses.

Type​

ChannelReorderWarehouses
​

Reorder the warehouses of a channel.

Requires the MANAGE_CHANNELSpermission.
Arguments
Type
