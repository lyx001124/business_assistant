# saleCataloguesAdd Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-catalogues-add
Document type: ecommerce-business

saleCataloguesAdd Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionRuleCreate
 and
promotionRuleUpdate
 mutations instead.

Adds products, categories, collections to a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

saleCataloguesAdd( id: ID! input: CatalogueInput!): SaleAddCatalogues @deprecated

Details

type SaleAddCatalogues { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

Arguments​

id
 ● 
ID!
​

ID of a sale.

input
 ● 
CatalogueInput!
​

Fields required to modify catalogue IDs of sale.

Type​

SaleAddCatalogues
​

Adds products, categories, collections to a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

Arguments
Type
