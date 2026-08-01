# orderSettings Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/queries/order-settings
Document type: ecommerce-business

orderSettings Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use the
channel
 query to fetch the
orderSettings
 field instead.

Order related settings from site settings. Returns
orderSettings
 for the first
channel
 in alphabetical order.

Requires the MANAGE_ORDERSpermission.

orderSettings: OrderSettings @deprecated

Details

type OrderSettings { automaticallyConfirmAllNewOrders: Boolean! automaticallyFulfillNonShippableGiftCard: Boolean! expireOrdersAfter: Minute markAsPaidStrategy: MarkAsPaidStrategyEnum! deleteExpiredOrdersAfter: Day! allowUnpaidOrders: Boolean! includeDraftOrderInVoucherUsage: Boolean! draftOrderLinePriceFreezePeriod: Hour useLegacyLineDiscountPropagation: Boolean!}

Type​

OrderSettings
​

Represents the channel-specific order settings.
Type
