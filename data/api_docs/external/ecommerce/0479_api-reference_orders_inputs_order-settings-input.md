# OrderSettingsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-settings-input
Document type: ecommerce-business

OrderSettingsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderSettingsInput { automaticallyConfirmAllNewOrders: Boolean automaticallyFulfillNonShippableGiftCard: Boolean expireOrdersAfter: Minute deleteExpiredOrdersAfter: Day markAsPaidStrategy: MarkAsPaidStrategyEnum allowUnpaidOrders: Boolean includeDraftOrderInVoucherUsage: Boolean draftOrderLinePriceFreezePeriod: Hour useLegacyLineDiscountPropagation: Boolean}

Fields​

automaticallyConfirmAllNewOrders
 ● 
Boolean
​

When disabled, all new orders from checkout will be marked as unconfirmed. When enabled orders from checkout will become unfulfilled immediately. By default set to True

automaticallyFulfillNonShippableGiftCard
 ● 
Boolean
​

When enabled, all non-shippable gift card orders will be fulfilled automatically. By default set to True.

expireOrdersAfter
 ● 
Minute
​

Expiration time in minutes. Default null - means do not expire any orders. Enter 0 or null to disable.

deleteExpiredOrdersAfter
 ● 
Day
​

The time in days after expired orders will be deleted.Allowed range is from 1 to 120.

markAsPaidStrategy
 ● 
MarkAsPaidStrategyEnum
​

Determine what strategy will be used to mark the order as paid. Based on the chosen option, the proper object will be created and attached to the order when it's manually marked as paid.

PAYMENT_FLOW
 - [default option] creates the
Payment
 object.

TRANSACTION_FLOW
 - creates the
TransactionItem
 object.

allowUnpaidOrders
 ● 
Boolean
​

Determine if it is possible to place unpaid order by calling
checkoutComplete
 mutation.

includeDraftOrderInVoucherUsage
 ● 
Boolean
​

Specify whether a coupon applied to draft orders will count toward voucher usage.

Warning: when switching this setting from
false
 to
true
, the vouchers will be disconnected from all draft orders.

Added in Saleor 3.18
This API is currently in Feature Preview and can be subject to changes at later point.

draftOrderLinePriceFreezePeriod
 ● 
Hour
​

Time in hours after which the draft order line price will be refreshed. Default value is 24 hours. Enter 0 or null to disable.

Added in Saleor 3.21
This API is currently in Feature Preview and can be subject to changes at later point.

useLegacyLineDiscountPropagation
 ● 
Boolean
​

This flag only affects orders created from checkout and applies specifically to vouchers of the types:
SPECIFIC_PRODUCT
 and
ENTIRE_ORDER
 with
applyOncePerOrder
 enabled.

When legacy propagation is enabled, discounts from these vouchers are represented as
OrderDiscount
 objects, attached to the order and returned in the
Order.discounts
 field. Additionally, percentage-based vouchers are converted to fixed-value discounts.

When legacy propagation is disabled, discounts are represented as
OrderLineDiscount
 objects, attached to individual lines and returned in the
OrderLine.discounts
 field. In this case, percentage-based vouchers retain their original type.
In future releases,
OrderLineDiscount
 will become the default behavior, and this flag will be deprecated and removed.

Added in Saleor 3.21

Member Of​

ChannelCreateInput
 input ● 
ChannelUpdateInput
 input
Fields
Member Of
