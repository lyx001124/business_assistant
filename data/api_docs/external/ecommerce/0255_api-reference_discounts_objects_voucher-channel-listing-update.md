# VoucherChannelListingUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-channel-listing-update
Document type: ecommerce-business

VoucherChannelListingUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Manage voucher's availability in channels.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_UPDATED (async): A voucher was updated.

type VoucherChannelListingUpdate { voucher: Voucher discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

voucher
 ● 
Voucher
​

An updated voucher instance.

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

voucherChannelListingUpdate
 mutation
Fields
Returned By
