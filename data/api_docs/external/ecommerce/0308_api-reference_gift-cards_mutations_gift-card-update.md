# giftCardUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-update
Document type: ecommerce-business

giftCardUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Update a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

giftCardUpdate( id: ID! input: GiftCardUpdateInput!): GiftCardUpdate

Details

type GiftCardUpdate { giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]! giftCard: GiftCard}

Arguments​

id
 ● 
ID!
​

ID of a gift card to update.

input
 ● 
GiftCardUpdateInput!
​

Fields required to update a gift card.

Type​

GiftCardUpdate
​

Update a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_UPDATED (async): A gift card was updated.

Arguments
Type
