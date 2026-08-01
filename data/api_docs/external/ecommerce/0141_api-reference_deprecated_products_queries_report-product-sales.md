# reportProductSales Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/products/queries/report-product-sales
Document type: ecommerce-business

reportProductSales Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
No longer supported

List of top selling products.

Requires the MANAGE_PRODUCTSpermission.

reportProductSales( period: ReportingPeriod! channel: String! before: String after: String first: Int last: Int): ProductVariantCountableConnection @deprecated

Details

type ProductVariantCountableConnection { pageInfo: PageInfo! edges: [ProductVariantCountableEdge!]! totalCount: Int}

Arguments​

period
 ● 
ReportingPeriod!
​

Span of time.

channel
 ● 
String!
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

Type​

ProductVariantCountableConnection
​

Arguments
Type
