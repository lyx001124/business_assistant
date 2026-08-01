# invoiceUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-update
Document type: ecommerce-business

invoiceUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates an invoice.

Requires the MANAGE_ORDERSpermission.

invoiceUpdate( id: ID! input: UpdateInvoiceInput!): InvoiceUpdate

Details

type InvoiceUpdate { invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

id
 ● 
ID!
​

ID of an invoice to update.

input
 ● 
UpdateInvoiceInput!
​

Fields to use when updating an invoice.

Type​

InvoiceUpdate
​

Updates an invoice.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
