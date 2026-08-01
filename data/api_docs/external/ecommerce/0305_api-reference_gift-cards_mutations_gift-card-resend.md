# giftCardResend Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/mutations/gift-card-resend
Document type: ecommerce-business

giftCardResend Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Resend a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for gift card resend.

giftCardResend( input: GiftCardResendInput!): GiftCardResend

Details

type GiftCardResend { giftCard: GiftCard errors: [GiftCardError!]!}

Arguments​

input
 ● 
GiftCardResendInput!
​

Fields required to resend a gift card.

Type​

GiftCardResend
​

Resend a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for gift card resend.

Arguments
Type
