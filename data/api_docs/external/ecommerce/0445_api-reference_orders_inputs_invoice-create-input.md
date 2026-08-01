# InvoiceCreateInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/invoice-create-input
Document type: ecommerce-business

InvoiceCreateInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input InvoiceCreateInput { number: String! url: String! metadata: [MetadataInput!] privateMetadata: [MetadataInput!]}

Fields​

number
 ● 
String!
​

Invoice number.

url
 ● 
String!
​

URL of an invoice to download.

metadata
 ● 
[MetadataInput!]
​

Fields required to update the invoice metadata. Can be read by any API client authorized to read the object it's attached to.

Warning: never store sensitive information, including financial data such as credit card details.

privateMetadata
 ● 
[MetadataInput!]
​

Fields required to update the invoice private metadata. Requires permissions to modify and to read the metadata of the object it's attached to.

Warning: never store sensitive information, including financial data such as credit card details.

Member Of​

invoiceCreate
 mutation
Fields
Member Of
