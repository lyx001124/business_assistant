# SaleChannelListingUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-channel-listing-update
Document type: ecommerce-business

SaleChannelListingUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Manage sale's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.

type SaleChannelListingUpdate { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

sale
 ● 
Sale
​

An updated sale instance.

errors
 ● 
[DiscountError!]!
​

Show deprecatedHide deprecated

discountErrors
 ● 
[DiscountError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

saleChannelListingUpdate
 mutation
Fields
Returned By
