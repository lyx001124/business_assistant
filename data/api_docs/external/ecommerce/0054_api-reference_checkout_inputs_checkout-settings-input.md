# CheckoutSettingsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/inputs/checkout-settings-input
Document type: ecommerce-business

CheckoutSettingsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input CheckoutSettingsInput { useLegacyErrorFlow: Boolean @deprecated automaticallyCompleteFullyPaidCheckouts: Boolean @deprecated automaticCompletion: CheckoutAutoCompleteInput allowLegacyGiftCardUse: Boolean}

Fields​

automaticCompletion
 ● 
CheckoutAutoCompleteInput
​

Settings for automatic completion of fully paid checkouts.

Added in Saleor 3.22

allowLegacyGiftCardUse
 ● 
Boolean
​

Default to
true
. Determines whether gift cards can be attached to a Checkout via
addPromoCode
 mutation. Usage of this mutation with gift cards is deprecated.

Added in Saleor 3.23
Show deprecatedHide deprecated

useLegacyErrorFlow
 ● 
Boolean
​
DEPRECATED
No longer supported
Default
true
. Determines if the checkout mutations should use legacy error flow. In legacy flow, all mutations can raise an exception unrelated to the requested action - (e.g. out-of-stock exception when updating checkoutShippingAddress.) If
false
, the errors will be aggregated in
checkout.problems
 field. Some of the
problems
 can block the finalizing checkout process. The legacy flow will be removed in Saleor 4.0. The flow with
checkout.problems
 will be the default one.

automaticallyCompleteFullyPaidCheckouts
 ● 
Boolean
​
DEPRECATED
Use
automatic_completion
 instead.
Default
false
. Determines if the paid checkouts should be automatically completed. This setting applies only to checkouts where payment was processed through transactions.When enabled, the checkout will be automatically completed once the checkout
authorize_status
 reaches
FULL
. This occurs when the total sum of charged and authorized transaction amounts equals or exceeds the checkout's total amount.
Added in Saleor 3.20

Member Of​

ChannelCreateInput
 input ● 
ChannelUpdateInput
 input
Fields
Member Of
