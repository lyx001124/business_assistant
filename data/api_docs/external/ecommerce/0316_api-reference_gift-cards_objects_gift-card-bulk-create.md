# GiftCardBulkCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-bulk-create
Document type: ecommerce-business

GiftCardBulkCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

type GiftCardBulkCreate { count: Int! giftCards: [GiftCard!]! errors: [GiftCardError!]!}

Fields​

count
 ● 
Int!
​

Returns how many objects were created.

giftCards
 ● 
[GiftCard!]!
​

List of created gift cards.

errors
 ● 
[GiftCardError!]!
​

Returned By​

giftCardBulkCreate
 mutation
Fields
Returned By
