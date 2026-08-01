# GiftCardBulkDeactivate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-bulk-deactivate
Document type: ecommerce-business

GiftCardBulkDeactivate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was deactivated.

type GiftCardBulkDeactivate { count: Int! errors: [GiftCardError!]!}

Fields​

count
 ● 
Int!
​

Returns how many objects were affected.

errors
 ● 
[GiftCardError!]!
​

Returned By​

giftCardBulkDeactivate
 mutation
Fields
Returned By
