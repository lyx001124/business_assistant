# saleChannelListingUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-channel-listing-update
Document type: ecommerce-business

saleChannelListingUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionRuleUpdate
 mutation instead.

Manage sale's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.

saleChannelListingUpdate( id: ID! input: SaleChannelListingInput!): SaleChannelListingUpdate @deprecated

Details

type SaleChannelListingUpdate { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

id
 ● 
ID!
​

ID of a sale to update.

input
 ● 
SaleChannelListingInput!
​

Fields required to update sale channel listings.

Type​

SaleChannelListingUpdate
​

Manage sale's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.
Arguments
Type
