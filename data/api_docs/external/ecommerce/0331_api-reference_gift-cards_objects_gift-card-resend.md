# GiftCardResend Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/gift-card-resend
Document type: ecommerce-business

GiftCardResend Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Resend a gift card.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for gift card resend.

type GiftCardResend { giftCard: GiftCard errors: [GiftCardError!]!}

Fields​

giftCard
 ● 
GiftCard
​

Gift card which has been sent.

errors
 ● 
[GiftCardError!]!
​

Returned By​

giftCardResend
 mutation
Fields
Returned By
