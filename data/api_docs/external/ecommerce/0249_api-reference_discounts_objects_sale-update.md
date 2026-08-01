# SaleUpdate Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-update
Document type: ecommerce-business

SaleUpdate Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

SALE_TOGGLE (async): Optionally triggered when a sale is started or stopped.

type SaleUpdate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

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

saleUpdate
 mutation
Fields
Returned By
