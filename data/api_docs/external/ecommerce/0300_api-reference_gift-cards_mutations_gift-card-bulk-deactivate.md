# giftCardBulkDeactivate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-bulk-deactivate
Document type: ecommerce-business

giftCardBulkDeactivate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was deactivated.

giftCardBulkDeactivate( ids: [ID!]!): GiftCardBulkDeactivate

Details

type GiftCardBulkDeactivate { count: Int! errors: [GiftCardError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of gift card IDs to deactivate.

Type​

GiftCardBulkDeactivate
​

Deactivate gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_STATUS_CHANGED (async): A gift card was deactivated.

Arguments
Type
