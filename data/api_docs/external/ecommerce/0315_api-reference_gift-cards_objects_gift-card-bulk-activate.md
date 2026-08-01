# GiftCardBulkActivate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-bulk-activate
Document type: ecommerce-business

GiftCardBulkActivate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

type GiftCardBulkActivate { count: Int! errors: [GiftCardError!]!}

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

giftCardBulkActivate
 mutation
Fields
Returned By
