# GiftCardBulkDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-bulk-delete
Document type: ecommerce-business

GiftCardBulkDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

type GiftCardBulkDelete { count: Int! errors: [GiftCardError!]!}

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

giftCardBulkDelete
 mutation
Fields
Returned By
