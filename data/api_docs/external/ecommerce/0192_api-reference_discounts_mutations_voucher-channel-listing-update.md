# voucherChannelListingUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/mutations/voucher-channel-listing-update
Document type: ecommerce-business

voucherChannelListingUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Manage voucher's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

voucherChannelListingUpdate( id: ID! input: VoucherChannelListingInput!): VoucherChannelListingUpdate

Details

type VoucherChannelListingUpdate { voucher: Voucher discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

id
 ● 
ID!
​

ID of a voucher to update.

input
 ● 
VoucherChannelListingInput!
​

Fields required to update voucher channel listings.

Type​

VoucherChannelListingUpdate
​

Manage voucher's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

Arguments
Type
