# giftCardBulkCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-bulk-create
Document type: ecommerce-business

giftCardBulkCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

giftCardBulkCreate( input: GiftCardBulkCreateInput!): GiftCardBulkCreate

Details

type GiftCardBulkCreate { count: Int! giftCards: [GiftCard!]! errors: [GiftCardError!]!}

Arguments​

input
 ● 
GiftCardBulkCreateInput!
​

Fields required to create gift cards.

Type​

GiftCardBulkCreate
​

Creates gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_CREATED (async): A gift card was created.

NOTIFY_USER (async): A notification for created gift card.

Arguments
Type
