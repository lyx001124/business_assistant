# giftCardDeactivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-deactivate
Document type: ecommerce-business

giftCardDeactivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was deactivated.

giftCardDeactivate( id: ID!): GiftCardDeactivate

Details

type GiftCardDeactivate { giftCard: GiftCard giftCardErrors: [GiftCardError!]! @deprecated errors: [GiftCardError!]!}

Arguments​

id
 ● 
ID!
​

ID of a gift card to deactivate.

Type​

GiftCardDeactivate
​

Deactivate a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was deactivated.

Arguments
Type
