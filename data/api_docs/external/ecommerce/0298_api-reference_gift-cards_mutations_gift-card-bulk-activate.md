# giftCardBulkActivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-bulk-activate
Document type: ecommerce-business

giftCardBulkActivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Activate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

giftCardBulkActivate( ids: [ID!]!): GiftCardBulkActivate

Details

type GiftCardBulkActivate { count: Int! errors: [GiftCardError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of gift card IDs to activate.

Type​

GiftCardBulkActivate
​

Activate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was activated.

Arguments
Type
