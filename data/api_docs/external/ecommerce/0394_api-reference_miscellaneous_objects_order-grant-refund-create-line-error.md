# OrderGrantRefundCreateLineError Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/order-grant-refund-create-line-error
Document type: ecommerce-business

OrderGrantRefundCreateLineError Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type OrderGrantRefundCreateLineError { field: String message: String code: OrderGrantRefundCreateLineErrorCode! lineId: ID!}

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
OrderGrantRefundCreateLineErrorCode!
​

The error code.

lineId
 ● 
ID!
​

The ID of the line related to the error.

Member Of​

OrderGrantRefundCreateError
 object
Fields
Member Of
