# giftCardTags Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/queries/gift-card-tags
Document type: ecommerce-business

giftCardTags Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
List of gift card tags.

Requires the MANAGE_GIFT_CARDpermission.

giftCardTags( filter: GiftCardTagFilterInput before: String after: String first: Int last: Int): GiftCardTagCountableConnection

Details

type GiftCardTagCountableConnection { pageInfo: PageInfo! edges: [GiftCardTagCountableEdge!]! totalCount: Int}

Arguments​

filter
 ● 
GiftCardTagFilterInput
​

Filtering options for gift card tags.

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

GiftCardTagCountableConnection
​

Arguments
Type
