# GiftCardFilterInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/inputs/gift-card-filter-input
Document type: ecommerce-business

GiftCardFilterInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input GiftCardFilterInput { isActive: Boolean metadata: [MetadataFilter!] tags: [String!] products: [ID!] usedBy: [ID!] used: Boolean currency: String currentBalance: PriceRangeInput initialBalance: PriceRangeInput code: String createdByEmail: String}

Fields​

isActive
 ● 
Boolean
​

metadata
 ● 
[MetadataFilter!]
​

tags
 ● 
[String!]
​

products
 ● 
[ID!]
​

usedBy
 ● 
[ID!]
​

used
 ● 
Boolean
​

currency
 ● 
String
​

currentBalance
 ● 
PriceRangeInput
​

initialBalance
 ● 
PriceRangeInput
​

code
 ● 
String
​

createdByEmail
 ● 
String
​

Member Of​

ExportGiftCardsInput
 input ● 
giftCards
 query
Fields
Member Of
