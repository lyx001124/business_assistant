# checkoutComplete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/mutations/checkout-complete
Document type: ecommerce-business

checkoutComplete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Completes the checkout. As a result a new order is created. The mutation allows to create the unpaid order when setting
orderSettings.allowUnpaidOrders
 for given
Channel
 is set to
true
. When
orderSettings.allowUnpaidOrders
 is set to
false
, checkout can be completed only when attached
Payment
/
TransactionItem
s fully cover the checkout's total. When processing the checkout with
Payment
, in case of required additional confirmation step like 3D secure, the
confirmationNeeded
 flag will be set to True and no order will be created until payment is confirmed with second call of this mutation.

Triggers the following webhook events:

SHIPPING_LIST_METHODS_FOR_CHECKOUT (sync): Optionally triggered when cached external shipping methods are invalid.

CHECKOUT_FILTER_SHIPPING_METHODS (sync): Optionally triggered when cached filtered shipping methods are invalid.

CHECKOUT_CALCULATE_TAXES (sync): Optionally triggered when checkout prices are expired.

ORDER_CREATED (async): Triggered when order is created.

NOTIFY_USER (async): A notification for order placement.

NOTIFY_USER (async): A staff notification for order placement.

ORDER_UPDATED (async): Triggered when order received the update after placement.

ORDER_PAID (async): Triggered when newly created order is paid.

ORDER_FULLY_PAID (async): Triggered when newly created order is fully paid.

ORDER_CONFIRMED (async): Optionally triggered when newly created order are automatically marked as confirmed.

checkoutComplete( checkoutId: ID id: ID metadata: [MetadataInput!] paymentData: JSONString redirectUrl: String storeSource: Boolean = false token: UUID): CheckoutComplete

Details

type CheckoutComplete { order: Order confirmationNeeded: Boolean! confirmationData: JSONString checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Arguments​

id
 ● 
ID
​

The checkout's ID.

metadata
 ● 
[MetadataInput!]
​

Fields required to update the checkout metadata. Can be read by any API client authorized to read the object it's attached to.

Warning: never store sensitive information, including financial data such as credit card details.

paymentData
 ● 
JSONString
​

Client-side generated data required to finalize the payment.

redirectUrl
 ● 
String
​

URL of a view where users should be redirected to see the order details. URL in RFC 1808 format.

Show deprecatedHide deprecated

checkoutId
 ● 
ID
​
DEPRECATED
Use
id
 instead.
The ID of the checkout.

storeSource
 ● 
Boolean
​
DEPRECATED
Use checkoutPaymentCreate for this action.
Determines whether to store the payment source for future usage.

token
 ● 
UUID
​
DEPRECATED
Use
id
 instead.
Checkout token.

Type​

CheckoutComplete
​

Completes the checkout. As a result a new order is created. The mutation allows to create the unpaid order when setting
orderSettings.allowUnpaidOrders
 for given
Channel
 is set to
true
. When
orderSettings.allowUnpaidOrders
 is set to
false
, checkout can be completed only when attached
Payment
/
TransactionItem
s fully cover the checkout's total. When processing the checkout with
Payment
, in case of required additional confirmation step like 3D secure, the
confirmationNeeded
 flag will be set to True and no order will be created until payment is confirmed with second call of this mutation.

Triggers the following webhook events:

SHIPPING_LIST_METHODS_FOR_CHECKOUT (sync): Optionally triggered when cached external shipping methods are invalid.

CHECKOUT_FILTER_SHIPPING_METHODS (sync): Optionally triggered when cached filtered shipping methods are invalid.

CHECKOUT_CALCULATE_TAXES (sync): Optionally triggered when checkout prices are expired.

ORDER_CREATED (async): Triggered when order is created.

NOTIFY_USER (async): A notification for order placement.

NOTIFY_USER (async): A staff notification for order placement.

ORDER_UPDATED (async): Triggered when order received the update after placement.

ORDER_PAID (async): Triggered when newly created order is paid.

ORDER_FULLY_PAID (async): Triggered when newly created order is fully paid.

ORDER_CONFIRMED (async): Optionally triggered when newly created order are automatically marked as confirmed.

Arguments
Type
