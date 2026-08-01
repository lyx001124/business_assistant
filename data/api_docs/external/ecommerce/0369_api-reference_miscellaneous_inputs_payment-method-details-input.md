# PaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/inputs/payment-method-details-input
Document type: ecommerce-business

PaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Details of the payment method used for the transaction. One of
card
,
other
, or
giftCard
 is required.

Added in Saleor 3.22

input PaymentMethodDetailsInput { card: CardPaymentMethodDetailsInput other: OtherPaymentMethodDetailsInput giftCard: GiftCardPaymentMethodDetailsInput}

Fields​

card
 ● 
CardPaymentMethodDetailsInput
​

Details of the card payment method used for the transaction.

other
 ● 
OtherPaymentMethodDetailsInput
​

Details of the non-card payment method used for this transaction.

giftCard
 ● 
GiftCardPaymentMethodDetailsInput
​

Details of the gift card payment method used for the transaction.

Added in Saleor 3.23

Member Of​

TransactionCreateInput
 input ● 
transactionEventReport
 mutation ● 
TransactionUpdateInput
 input
Fields
Member Of
