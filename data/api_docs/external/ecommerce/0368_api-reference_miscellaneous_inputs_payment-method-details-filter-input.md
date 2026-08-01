# PaymentMethodDetailsFilterInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/inputs/payment-method-details-filter-input
Document type: ecommerce-business

PaymentMethodDetailsFilterInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input PaymentMethodDetailsFilterInput { type: PaymentMethodTypeEnumFilterInput card: PaymentMethodDetailsCardFilterInput}

Fields​

type
 ● 
PaymentMethodTypeEnumFilterInput
​

Filter by payment method type used to pay for the order.

card
 ● 
PaymentMethodDetailsCardFilterInput
​

Filter by card details used to pay for the order. Skips
type
 filter if provided.

Member Of​

TransactionFilterInput
 input
Fields
Member Of
