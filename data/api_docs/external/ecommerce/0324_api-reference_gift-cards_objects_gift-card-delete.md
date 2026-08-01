# GiftCardDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-delete
Document type: ecommerce-business

GiftCardDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

type GiftCardDelete { giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]! giftCard: GiftCard}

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

giftCardDelete
 mutation
Fields
Returned By
