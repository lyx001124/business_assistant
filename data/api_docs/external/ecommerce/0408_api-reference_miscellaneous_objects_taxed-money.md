# TaxedMoney Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/taxed-money
Document type: ecommerce-business

TaxedMoney Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents a monetary value with taxes. In cases where taxes were not applied, net and gross values will be equal.

type TaxedMoney { currency: String! gross: Money! net: Money! tax: Money!}

Fields​

currency
 ● 
String!
​

Currency code.

gross
 ● 
Money!
​

Amount of money including taxes.

net
 ● 
Money!
​

Amount of money without taxes.

tax
 ● 
Money!
​

Amount of taxes.

Returned By​

ordersTotal
 query

Member Of​

Checkout
 object ● 
CheckoutLine
 object ● 
Order
 object ● 
OrderLine
 object ● 
ProductPricingInfo
 object ● 
ProductVariant
 object ● 
TaxedMoneyRange
 object ● 
VariantPricingInfo
 object
Fields
Returned By
Member Of
