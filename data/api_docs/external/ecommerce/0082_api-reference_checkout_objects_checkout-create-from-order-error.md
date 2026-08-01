# CheckoutCreateFromOrderError Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-create-from-order-error
Document type: ecommerce-business

CheckoutCreateFromOrderError Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type CheckoutCreateFromOrderError { field: String message: String code: CheckoutCreateFromOrderErrorCode!}

Fields​

field
 ● 
String
​

Name of a field that caused the error. A value of
null
 indicates that the error isn't associated with a particular field.

message
 ● 
String
​

The error message.

code
 ● 
CheckoutCreateFromOrderErrorCode!
​

The error code.

Member Of​

CheckoutCreateFromOrder
 object
Fields
Member Of
