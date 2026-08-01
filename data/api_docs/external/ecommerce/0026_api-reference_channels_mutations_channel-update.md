# channelUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/mutations/channel-update
Document type: ecommerce-business

channelUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Update a channel.

Requires the MANAGE_CHANNELSpermission.
Requires one of the following permissions when updating only `orderSettings` field: `MANAGE_CHANNELS``MANAGE_ORDERS`
Requires one of the following permissions when updating only `checkoutSettings` field: `MANAGE_CHANNELS``MANAGE_CHECKOUTS`
Requires one of the following permissions when updating only `paymentSettings` field: `MANAGE_CHANNELS``HANDLE_PAYMENTS`

Triggers the following webhook events:

CHANNEL_UPDATED (async): A channel was updated.

CHANNEL_METADATA_UPDATED (async): Optionally triggered when public or private metadata is updated.

channelUpdate( id: ID! input: ChannelUpdateInput!): ChannelUpdate

Details

type ChannelUpdate { channelErrors: [ChannelError!]! @deprecated errors: [ChannelError!]! channel: Channel}

Arguments​

id
 ● 
ID!
​

ID of a channel to update.

input
 ● 
ChannelUpdateInput!
​

Fields required to update a channel.

Type​

ChannelUpdate
​

Update a channel.

Requires the MANAGE_CHANNELSpermission.
Requires one of the following permissions when updating only `orderSettings` field: `MANAGE_CHANNELS``MANAGE_ORDERS`
Requires one of the following permissions when updating only `checkoutSettings` field: `MANAGE_CHANNELS``MANAGE_CHECKOUTS`
Requires one of the following permissions when updating only `paymentSettings` field: `MANAGE_CHANNELS``HANDLE_PAYMENTS`

Triggers the following webhook events:

CHANNEL_UPDATED (async): A channel was updated.

CHANNEL_METADATA_UPDATED (async): Optionally triggered when public or private metadata is updated.

Arguments
Type
