# CardPaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/inputs/card-payment-method-details-input
Document type: ecommerce-business

CardPaymentMethodDetailsInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input CardPaymentMethodDetailsInput { name: String! brand: String firstDigits: String lastDigits: String expMonth: Int expYear: Int}

Fields​

name
 ● 
String!
​

Name of the payment method used for the transaction. Max length is 256 characters.

brand
 ● 
String
​

Brand of the payment method used for the transaction. Max length is 40 characters.

firstDigits
 ● 
String
​

First digits of the card used for the transaction. Max length is 4 characters.

lastDigits
 ● 
String
​

Last digits of the card used for the transaction. Max length is 4 characters.

expMonth
 ● 
Int
​

Expiration month of the card used for the transaction. Value must be between 1 and 12.

expYear
 ● 
Int
​

Expiration year of the card used for the transaction. Value must be between 2000 and 9999.

Member Of​

PaymentMethodDetailsInput
 input
Fields
Member Of
