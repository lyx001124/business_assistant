# ExportGiftCardsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/inputs/export-gift-cards-input
Document type: ecommerce-business

ExportGiftCardsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input ExportGiftCardsInput { scope: ExportScope! filter: GiftCardFilterInput ids: [ID!] fileType: FileTypesEnum!}

Fields​

scope
 ● 
ExportScope!
​

Determine which gift cards should be exported.

filter
 ● 
GiftCardFilterInput
​

Filtering options for gift cards.

ids
 ● 
[ID!]
​

List of gift cards IDs to export.

fileType
 ● 
FileTypesEnum!
​

Type of exported file.

Member Of​

exportGiftCards
 mutation
Fields
Member Of
