# saleCataloguesRemove Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-catalogues-remove
Document type: ecommerce-business

saleCataloguesRemove Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionRuleUpdate
 and
promotionRuleDelete
 mutations instead.

Removes products, categories, collections from a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

saleCataloguesRemove( id: ID! input: CatalogueInput!): SaleRemoveCatalogues @deprecated

Details

type SaleRemoveCatalogues { sale: Sale discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]!}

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

SaleRemoveCatalogues
​

Removes products, categories, collections from a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

Arguments
Type
