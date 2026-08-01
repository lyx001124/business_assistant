# invoiceCreate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-create
Document type: ecommerce-business

invoiceCreate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Creates a ready to send invoice.

Requires the MANAGE_ORDERSpermission.

invoiceCreate( input: InvoiceCreateInput! orderId: ID!): InvoiceCreate

Details

type InvoiceCreate { invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

input
 ● 
InvoiceCreateInput!
​

Fields required when creating an invoice.

orderId
 ● 
ID!
​

ID of the order related to invoice.

Type​

InvoiceCreate
​

Creates a ready to send invoice.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
