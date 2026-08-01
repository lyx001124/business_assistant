# ordersTotal Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/queries/orders-total
Document type: ecommerce-business

ordersTotal Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
No longer supported

Return the total sales amount from a specific period.

Requires the MANAGE_ORDERSpermission.

ordersTotal( period: ReportingPeriod channel: String): TaxedMoney @deprecated

Details

type TaxedMoney { currency: String! gross: Money! net: Money! tax: Money!}

Arguments​

period
 ● 
ReportingPeriod
​

A period of time.

channel
 ● 
String
​

Slug of a channel for which the data should be returned.

Type​

TaxedMoney
​

Represents a monetary value with taxes. In cases where taxes were not applied, net and gross values will be equal.
Arguments
Type
