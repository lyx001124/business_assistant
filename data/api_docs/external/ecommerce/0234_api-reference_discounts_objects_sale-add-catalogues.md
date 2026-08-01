# SaleAddCatalogues Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-add-catalogues
Document type: ecommerce-business

SaleAddCatalogues Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Adds products, categories, collections to a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

type SaleAddCatalogues { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Fields​

sale
 ● 
Sale
​

Sale of which catalogue IDs will be modified.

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

saleCataloguesAdd
 mutation
Fields
Returned By
