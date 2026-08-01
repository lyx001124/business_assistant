# giftCardActivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-activate
Document type: ecommerce-business

giftCardActivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

giftCardActivate( id: ID!): GiftCardActivate

Details

type GiftCardActivate { giftCard: GiftCard giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]!}

Arguments​

id
 ● 
ID!
​

ID of a gift card to activate.

Type​

GiftCardActivate
​

Activate a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

Arguments
Type
