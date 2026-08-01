# checkoutLines Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/queries/checkout-lines
Document type: ecommerce-business

checkoutLines Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
List of checkout lines. The query will not initiate any external requests, including fetching external shipping methods, filtering available shipping methods, or performing external tax calculations.

Requires the MANAGE_CHECKOUTSpermission.

checkoutLines( before: String after: String first: Int last: Int): CheckoutLineCountableConnection

Details

type CheckoutLineCountableConnection { pageInfo: PageInfo! edges: [CheckoutLineCountableEdge!]! totalCount: Int}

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

CheckoutLineCountableConnection
​

Arguments
Type
