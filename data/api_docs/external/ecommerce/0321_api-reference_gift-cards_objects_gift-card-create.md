# GiftCardCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-create
Document type: ecommerce-business

GiftCardCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

type GiftCardCreate { giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]! giftCard: GiftCard}

Fields​

errors
 ● 
[GiftCardError!]!
​

giftCard
 ● 
GiftCard
​

Show deprecatedHide deprecated

giftCardErrors
 ● 
[GiftCardError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

giftCardCreate
 mutation
Fields
Returned By
