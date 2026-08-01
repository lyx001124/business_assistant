# GiftCardPaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/inputs/gift-card-payment-method-details-input
Document type: ecommerce-business

GiftCardPaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input GiftCardPaymentMethodDetailsInput { name: String! brand: String lastChars: String}

Fields​

name
 ● 
String!
​

Name of the payment method used for the transaction. Max length is 256 characters.

Added in Saleor 3.23

brand
 ● 
String
​

Brand of the gift card used for the transaction. Max length is 40 characters.

Added in Saleor 3.23

lastChars
 ● 
String
​

Last characters of the gift card used for the transaction. Max length is 4 characters.

Added in Saleor 3.23

Member Of​

PaymentMethodDetailsInput
 input
Fields
Member Of
