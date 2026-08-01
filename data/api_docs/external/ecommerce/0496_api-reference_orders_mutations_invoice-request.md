# invoiceRequest Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-request
Document type: ecommerce-business

invoiceRequest Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Request an invoice for the order using plugin.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_REQUESTED (async): An invoice was requested.

invoiceRequest( number: String orderId: ID!): InvoiceRequest

Details

type InvoiceRequest { order: Order invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

number
 ● 
String
​

Invoice number, if not provided it will be generated.

orderId
 ● 
ID!
​

ID of the order related to invoice.

Type​

InvoiceRequest
​

Request an invoice for the order using plugin.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_REQUESTED (async): An invoice was requested.

Arguments
Type
