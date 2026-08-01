# SaleDelete Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-delete
Document type: ecommerce-business

SaleDelete Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

type SaleDelete { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

Fields​

errors
 ● 
[DiscountError!]!
​

sale
 ● 
Sale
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

saleDelete
 mutation
Fields
Returned By
