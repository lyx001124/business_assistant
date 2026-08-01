# ChannelError Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/objects/channel-error
Document type: ecommerce-business

ChannelError Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type ChannelError { field: String message: String code: ChannelErrorCode! shippingZones: [ID!] warehouses: [ID!]}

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
ChannelErrorCode!
​

The error code.

shippingZones
 ● 
[ID!]
​

List of shipping zone IDs which causes the error.

warehouses
 ● 
[ID!]
​

List of warehouses IDs which causes the error.

Member Of​

ChannelActivate
 object ● 
ChannelCreate
 object ● 
ChannelDeactivate
 object ● 
ChannelDelete
 object ● 
ChannelReorderWarehouses
 object ● 
ChannelUpdate
 object
Fields
Member Of
