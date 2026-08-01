# saleDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-delete
Document type: ecommerce-business

saleDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionDelete
 mutation instead.

Deletes a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

saleDelete( id: ID!): SaleDelete @deprecated

Details

type SaleDelete { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

Arguments​

id
 ● 
ID!
​

ID of a sale to delete.

Type​

SaleDelete
​

Deletes a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_DELETED (async): A sale was deleted.

Arguments
Type
