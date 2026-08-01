# DraftOrderCreateInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/draft-order-create-input
Document type: ecommerce-business

DraftOrderCreateInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input DraftOrderCreateInput { billingAddress: AddressInput saveBillingAddress: Boolean user: ID userEmail: String discount: PositiveDecimal @deprecated shippingAddress: AddressInput saveShippingAddress: Boolean shippingMethod: ID voucher: ID @deprecated voucherCode: String customerNote: String channelId: ID redirectUrl: String externalReference: String metadata: [MetadataInput!] privateMetadata: [MetadataInput!] languageCode: LanguageCodeEnum lines: [OrderLineCreateInput!]}

Fields​

billingAddress
 ● 
AddressInput
​

Billing address of the customer.

saveBillingAddress
 ● 
Boolean
​

Indicates whether the billing address should be saved to the user’s address book upon draft order completion. Can only be set when a billing address is provided. If not specified along with the address, the default behavior is to not save the address.

Added in Saleor 3.21

user
 ● 
ID
​

Customer associated with the draft order.

userEmail
 ● 
String
​

Email address of the customer.

shippingAddress
 ● 
AddressInput
​

Shipping address of the customer.

saveShippingAddress
 ● 
Boolean
​

Indicates whether the shipping address should be saved to the user’s address book upon draft order completion.Can only be set when a shipping address is provided. If not specified along with the address, the default behavior is to not save the address.

Added in Saleor 3.21

shippingMethod
 ● 
ID
​

ID of a selected shipping method.

voucherCode
 ● 
String
​

A code of the voucher associated with the order.

Added in Saleor 3.18

customerNote
 ● 
String
​

A note from a customer. Visible by customers in the order summary.

channelId
 ● 
ID
​

ID of the channel associated with the order.

redirectUrl
 ● 
String
​

URL of a view where users should be redirected to see the order details. URL in RFC 1808 format.

externalReference
 ● 
String
​

External ID of this order.

metadata
 ● 
[MetadataInput!]
​

Order public metadata.

Added in Saleor 3.21. Can be read by any API client authorized to read the object it's attached to.

Warning: never store sensitive information, including financial data such as credit card details.

privateMetadata
 ● 
[MetadataInput!]
​

Order private metadata.

Added in Saleor 3.21. Requires permissions to modify and to read the metadata of the object it's attached to.

Warning: never store sensitive information, including financial data such as credit card details.

languageCode
 ● 
LanguageCodeEnum
​

Order language code.

Added in Saleor 3.21

lines
 ● 
[OrderLineCreateInput!]
​

Variant line input consisting of variant ID and quantity of products.

Show deprecatedHide deprecated

discount
 ● 
PositiveDecimal
​
DEPRECATED
Providing a value for the field has no effect. Use
orderDiscountAdd
 mutation instead.
Discount amount for the order.

voucher
 ● 
ID
​
DEPRECATED
Use
voucherCode
 instead.
ID of the voucher associated with the order.

Member Of​

draftOrderCreate
 mutation
Fields
Member Of
