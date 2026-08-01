# promotions Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/queries/promotions
Document type: ecommerce-business

promotions Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
List of the promotions.

Requires the MANAGE_DISCOUNTSpermission.

promotions( where: PromotionWhereInput sortBy: PromotionSortingInput before: String after: String first: Int last: Int): PromotionCountableConnection

Details

type PromotionCountableConnection { pageInfo: PageInfo! edges: [PromotionCountableEdge!]! totalCount: Int}

Arguments​

where
 ● 
PromotionWhereInput
​

Where filtering options for promotions.

sortBy
 ● 
PromotionSortingInput
​

Sort promotions.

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

PromotionCountableConnection
​

Arguments
Type
