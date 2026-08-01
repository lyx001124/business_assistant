# sales Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/queries/sales
Document type: ecommerce-business

sales Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use the
promotions
 query instead.

List of the shop's sales.

Requires the MANAGE_DISCOUNTSpermission.

sales( filter: SaleFilterInput sortBy: SaleSortingInput query: String channel: String before: String after: String first: Int last: Int): SaleCountableConnection @deprecated

Details

type SaleCountableConnection { pageInfo: PageInfo! edges: [SaleCountableEdge!]! totalCount: Int}

Arguments​

filter
 ● 
SaleFilterInput
​

Filtering options for sales.

sortBy
 ● 
SaleSortingInput
​

Sort sales.

channel
 ● 
String
​

Slug of a channel for which the data should be returned.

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

Show deprecatedHide deprecated

query
 ● 
String
​
DEPRECATED
Use
filter.search
 input instead.
Search sales by name, value or type.

Type​

SaleCountableConnection
​

Arguments
Type
