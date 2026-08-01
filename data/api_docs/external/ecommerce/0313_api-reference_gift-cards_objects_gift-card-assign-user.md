# GiftCardAssignUser Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-assign-user
Document type: ecommerce-business

GiftCardAssignUser Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Restrict a gift card so only the given customer can use it.

Added in Saleor 3.23.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

type GiftCardAssignUser { giftCard: GiftCard giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]!}

Fields​

giftCard
 ● 
GiftCard
​

The assigned gift card.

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

giftCardAssignUser
 mutation
Fields
Returned By
