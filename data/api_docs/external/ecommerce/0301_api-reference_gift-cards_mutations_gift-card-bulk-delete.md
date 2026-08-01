# giftCardBulkDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-bulk-delete
Document type: ecommerce-business

giftCardBulkDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

giftCardBulkDelete( ids: [ID!]!): GiftCardBulkDelete

Details

type GiftCardBulkDelete { count: Int! errors: [GiftCardError!]!}

Arguments​

ids
 ● 
[ID!]!
​

List of gift card IDs to delete.

Type​

GiftCardBulkDelete
​

Deletes gift cards.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

GIFT_CARD_DELETED (async): A gift card was deleted.

Arguments
Type
