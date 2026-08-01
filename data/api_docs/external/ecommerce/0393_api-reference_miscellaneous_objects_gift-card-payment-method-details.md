# GiftCardPaymentMethodDetails Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/gift-card-payment-method-details
Document type: ecommerce-business

GiftCardPaymentMethodDetails Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents a gift card payment method used for a transaction.

Added in Saleor 3.23

type GiftCardPaymentMethodDetails implements PaymentMethodDetails { name: String! brand: String lastChars: String isSaleorGiftcard: Boolean!}

Fields​

name
 ● 
String!
​

Name of the gift card.

brand
 ● 
String
​

Brand of the gift card.

Added in Saleor 3.23

lastChars
 ● 
String
​

Last characters of the gift card code. Max 4 characters.

Added in Saleor 3.23

isSaleorGiftcard
 ● 
Boolean!
​

Indicates whether the gift card is a built-in Saleor gift card.

Added in Saleor 3.23

Interfaces​

PaymentMethodDetails
​

Represents a payment method used for a transaction.

Added in Saleor 3.22
Fields
Interfaces
