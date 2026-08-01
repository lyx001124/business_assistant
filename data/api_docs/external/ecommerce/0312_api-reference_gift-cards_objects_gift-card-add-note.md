# GiftCardAddNote Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-add-note
Document type: ecommerce-business

GiftCardAddNote Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Adds note to the gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

type GiftCardAddNote { giftCard: GiftCard event: GiftCardEvent errors: [GiftCardError!]!}

Fields​

giftCard
 ● 
GiftCard
​

Gift card with the note added.

event
 ● 
GiftCardEvent
​

Gift card note created.

errors
 ● 
[GiftCardError!]!
​

Returned By​

giftCardAddNote
 mutation
Fields
Returned By
