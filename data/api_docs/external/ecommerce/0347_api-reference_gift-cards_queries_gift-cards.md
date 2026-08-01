# giftCards Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/queries/gift-cards
Document type: ecommerce-business

giftCards Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
List of gift cards.

Requires the MANAGE_GIFT_CARDpermission.

giftCards( sortBy: GiftCardSortingInput filter: GiftCardFilterInput search: String before: String after: String first: Int last: Int): GiftCardCountableConnection

Details

type GiftCardCountableConnection { pageInfo: PageInfo! edges: [GiftCardCountableEdge!]! totalCount: Int}

Arguments​

sortBy
 ● 
GiftCardSortingInput
​

Sort gift cards.

filter
 ● 
GiftCardFilterInput
​

Filtering options for gift cards.

search
 ● 
String
​

Search gift cards by email and name of user, who created or used the gift card, and by code.

before
 ● 
String
​

Return the elements in the list that come before the specified cursor.

after
 ● 
String
​

Return the elements in the list that come after the specified cursor.

first
 ● 
Int
​

Retrieve the first n elements from the list. Note that the system only allows fetching a maximum of 100 objects in a single query.

last
 ● 
Int
​

Retrieve the last n elements from the list. Note that the system only allows fetching a maximum of 100 objects in a single query.

Type​

GiftCardCountableConnection
​

Arguments
Type
