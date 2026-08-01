# homepageEvents Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/queries/homepage-events
Document type: ecommerce-business

homepageEvents Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
No longer supported

List of activity events to display on homepage (at the moment it only contains order-events).

Requires the MANAGE_ORDERSpermission.

homepageEvents( before: String after: String first: Int last: Int): OrderEventCountableConnection @deprecated

Details

type OrderEventCountableConnection { pageInfo: PageInfo! edges: [OrderEventCountableEdge!]! totalCount: Int}

Arguments​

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

OrderEventCountableConnection
​

Arguments
Type
