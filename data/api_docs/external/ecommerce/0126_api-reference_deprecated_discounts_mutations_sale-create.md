# saleCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/sale-create
Document type: ecommerce-business

saleCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
promotionCreate
 mutation instead.

Creates a new sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_CREATED (async): A sale was created.

saleCreate( input: SaleInput!): SaleCreate @deprecated

Details

type SaleCreate { discountErrors: [DiscountError!]! @deprecated errors: [DiscountError!]! sale: Sale}

Arguments​

input
 ● 
SaleInput!
​

Fields required to create a sale.

Type​

SaleCreate
​

Creates a new sale.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

SALE_CREATED (async): A sale was created.

Arguments
Type
