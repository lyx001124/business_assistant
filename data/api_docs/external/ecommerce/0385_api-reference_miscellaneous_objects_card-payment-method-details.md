# CardPaymentMethodDetails Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/card-payment-method-details
Document type: ecommerce-business

CardPaymentMethodDetails Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents a card payment method used for a transaction.

Added in Saleor 3.22

type CardPaymentMethodDetails implements PaymentMethodDetails { name: String! brand: String firstDigits: String lastDigits: String expMonth: Int expYear: Int}

Fields​

name
 ● 
String!
​

Name of the payment method.

brand
 ● 
String
​

Card brand.

firstDigits
 ● 
String
​

First 4 digits of the card number.

lastDigits
 ● 
String
​

Last 4 digits of the card number.

expMonth
 ● 
Int
​

Two-digit number representing the card’s expiration month.

expYear
 ● 
Int
​

Four-digit number representing the card’s expiration year.

Interfaces​

PaymentMethodDetails
​

Represents a payment method used for a transaction.

Added in Saleor 3.22
Fields
Interfaces
