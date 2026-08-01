# GiftCardActivate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-activate
Document type: ecommerce-business

GiftCardActivate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

type GiftCardActivate { giftCard: GiftCard giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]!}

Fields​

giftCard
 ● 
GiftCard
​

Activated gift card.

errors
 ● 
[GiftCardError!]!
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

giftCardActivate
 mutation
Fields
Returned By
