# CheckoutLineCountableConnection Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-line-countable-connection
Document type: ecommerce-business

CheckoutLineCountableConnection Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type CheckoutLineCountableConnection { pageInfo: PageInfo! edges: [CheckoutLineCountableEdge!]! totalCount: Int}

Fields​

pageInfo
 ● 
PageInfo!
​

Pagination data for this connection.

edges
 ● 
[CheckoutLineCountableEdge!]!
​

totalCount
 ● 
Int
​

A total count of items in the collection.

Returned By​

checkoutLines
 query
Fields
Returned By
