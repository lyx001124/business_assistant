# giftCardUnassignUser Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-unassign-user
Document type: ecommerce-business

giftCardUnassignUser Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Remove a customer restriction from a gift card.

Added in Saleor 3.23.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

giftCardUnassignUser( id: ID!): GiftCardUnassignUser

Details

type GiftCardUnassignUser { giftCard: GiftCard giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]!}

Arguments​

id
 ● 
ID!
​

ID of the gift card.

Type​

GiftCardUnassignUser
​

Remove a customer restriction from a gift card.

Added in Saleor 3.23.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

Arguments
Type
