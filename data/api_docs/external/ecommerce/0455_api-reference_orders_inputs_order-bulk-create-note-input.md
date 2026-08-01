# OrderBulkCreateNoteInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-bulk-create-note-input
Document type: ecommerce-business

OrderBulkCreateNoteInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderBulkCreateNoteInput { message: String! date: DateTime userId: ID userEmail: ID userExternalReference: ID appId: ID}

Fields​

message
 ● 
String!
​

Note message. Max characters: 255.

date
 ● 
DateTime
​

The date associated with the message.

userId
 ● 
ID
​

The user ID associated with the message.

userEmail
 ● 
ID
​

The user email associated with the message.

userExternalReference
 ● 
ID
​

The user external ID associated with the message.

appId
 ● 
ID
​

The app ID associated with the message.

Member Of​

OrderBulkCreateInput
 input
Fields
Member Of
