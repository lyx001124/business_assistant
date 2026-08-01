# SaleSortingInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/inputs/sale-sorting-input
Document type: ecommerce-business

SaleSortingInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input SaleSortingInput { direction: OrderDirection! channel: String @deprecated field: SaleSortField!}

Fields​

direction
 ● 
OrderDirection!
​

Specifies the direction in which to sort sales.

field
 ● 
SaleSortField!
​

Sort sales by the selected field.

Show deprecatedHide deprecated

channel
 ● 
String
​
DEPRECATED
Use root-level channel argument instead.
Specifies the channel in which to sort the data.

Member Of​

sales
 query
Fields
Member Of
