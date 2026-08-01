# giftCardDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-delete
Document type: ecommerce-business

giftCardDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

giftCardDelete( id: ID!): GiftCardDelete

Details

type GiftCardDelete { giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]! giftCard: GiftCard}

Arguments​

id
 ● 
ID!
​

ID of the gift card to delete.

Type​

GiftCardDelete
​

Deletes gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

Arguments
Type
