# SaleBulkDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-bulk-delete
Document type: ecommerce-business

SaleBulkDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes sales.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

type SaleBulkDelete { count: Int! discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

count
 ● 
Int!
​

Returns how many objects were affected.

errors
 ● 
[DiscountError!]!
​

Show deprecatedHide deprecated

discountErrors
 ● 
[DiscountError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

saleBulkDelete
 mutation
Fields
Returned By
