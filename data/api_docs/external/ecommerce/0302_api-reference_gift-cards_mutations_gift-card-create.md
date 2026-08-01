# giftCardCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-create
Document type: ecommerce-business

giftCardCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

giftCardCreate( input: GiftCardCreateInput!): GiftCardCreate

Details

type GiftCardCreate { giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]! giftCard: GiftCard}

Arguments​

input
 ● 
GiftCardCreateInput!
​

Fields required to create a gift card.

Type​

GiftCardCreate
​

Creates a new gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

Arguments
Type
