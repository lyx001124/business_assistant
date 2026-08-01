# TransactionFilterInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/transaction-filter-input
Document type: ecommerce-business

TransactionFilterInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Filter input for transactions.

input TransactionFilterInput { paymentMethodDetails: PaymentMethodDetailsFilterInput pspReference: StringFilterInput metadata: MetadataFilterInput}

Fields​

paymentMethodDetails
 ● 
PaymentMethodDetailsFilterInput
​

Filter by payment method details used to pay for the order.

pspReference
 ● 
StringFilterInput
​

Filter by PSP reference of transactions.

Added in Saleor 3.22

metadata
 ● 
MetadataFilterInput
​

Filter by metadata fields of transactions.

Member Of​

DraftOrderWhereInput
 input ● 
OrderWhereInput
 input
Fields
Member Of
