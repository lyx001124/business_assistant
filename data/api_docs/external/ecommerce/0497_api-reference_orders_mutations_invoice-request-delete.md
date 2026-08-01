# invoiceRequestDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-request-delete
Document type: ecommerce-business

invoiceRequestDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Requests deletion of an invoice.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_DELETED (async): An invoice was requested to delete.

invoiceRequestDelete( id: ID!): InvoiceRequestDelete

Details

type InvoiceRequestDelete { invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

id
 ● 
ID!
​

ID of an invoice to request the deletion.

Type​

InvoiceRequestDelete
​

Requests deletion of an invoice.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_DELETED (async): An invoice was requested to delete.

Arguments
Type
