# SaleRemoveCatalogues Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/sale-remove-catalogues
Document type: ecommerce-business

SaleRemoveCatalogues Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Removes products, categories, collections from a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

type SaleRemoveCatalogues { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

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

saleCataloguesRemove
 mutation
Fields
Returned By
