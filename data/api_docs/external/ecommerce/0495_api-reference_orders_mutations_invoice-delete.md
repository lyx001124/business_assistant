# invoiceDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-delete
Document type: ecommerce-business

invoiceDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes an invoice.

Requires the MANAGE_ORDERSpermission.

invoiceDelete( id: ID!): InvoiceDelete

Details

type InvoiceDelete { invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

id
 ● 
ID!
​

ID of an invoice to delete.

Type​

InvoiceDelete
​

Deletes an invoice.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
