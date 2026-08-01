# GiftCardBulkCreateInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/inputs/gift-card-bulk-create-input
Document type: ecommerce-business

GiftCardBulkCreateInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input GiftCardBulkCreateInput { count: Int! balance: PriceInput! tags: [String!] expiryDate: Date isActive: Boolean!}

Fields​

count
 ● 
Int!
​

The number of cards to issue.

balance
 ● 
PriceInput!
​

Balance of the gift card.

tags
 ● 
[String!]
​

The gift card tags.

expiryDate
 ● 
Date
​

The gift card expiry date.

isActive
 ● 
Boolean!
​

Determine if gift card is active.

Member Of​

giftCardBulkCreate
 mutation
Fields
Member Of
