# SaleCreate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-create
Document type: ecommerce-business

SaleCreate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a new sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_CREATED (async): A sale was created.

type SaleCreate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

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

saleCreate
 mutation
Fields
Returned By
