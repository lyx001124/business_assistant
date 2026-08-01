# saleUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-update
Document type: ecommerce-business

saleUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionUpdate
 mutation instead.

Updates a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

SALE_TOGGLE (async): Optionally triggered when a sale is started or stopped.

saleUpdate( id: ID! input: SaleInput!): SaleUpdate @deprecated

Details

type SaleUpdate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

Arguments​

id
 ● 
ID!
​

ID of a sale to update.

input
 ● 
SaleInput!
​

Fields required to update a sale.

Type​

SaleUpdate
​

Updates a sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_UPDATED (async): A sale was updated.

SALE_TOGGLE (async): Optionally triggered when a sale is started or stopped.

Arguments
Type
