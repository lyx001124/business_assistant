# VoucherChannelListing Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-channel-listing
Document type: ecommerce-business

VoucherChannelListing Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents voucher channel listing.

type VoucherChannelListing implements Node { id: ID! channel: Channel! discountValue: Float! currency: String! minSpent: Money}

Fields​

id
 ● 
ID!
​

The ID of channel listing.

channel
 ● 
Channel!
​

The channel in which voucher can be applied.

discountValue
 ● 
Float!
​

The value of the discount on voucher in a channel.

currency
 ● 
String!
​

Currency code for voucher in a channel.

minSpent
 ● 
Money
​

Minimum order value for voucher to apply in channel.

Interfaces​

Node
​

An object with an ID

Member Of​

Voucher
 object
Fields
Interfaces
Member Of
