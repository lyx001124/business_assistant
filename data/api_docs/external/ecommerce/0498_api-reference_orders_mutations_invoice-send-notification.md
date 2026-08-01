# invoiceSendNotification Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/mutations/invoice-send-notification
Document type: ecommerce-business

invoiceSendNotification Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Send an invoice notification to the customer.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_SENT (async): A notification for invoice send

NOTIFY_USER (async): A notification for invoice send

invoiceSendNotification( id: ID!): InvoiceSendNotification

Details

type InvoiceSendNotification { invoiceErrors: [InvoiceError!]! @deprecated errors: [InvoiceError!]! invoice: Invoice}

Arguments​

id
 ● 
ID!
​

ID of an invoice to be sent.

Type​

InvoiceSendNotification
​

Send an invoice notification to the customer.

Requires the MANAGE_ORDERSpermission.

Triggers the following webhook events:

INVOICE_SENT (async): A notification for invoice send

NOTIFY_USER (async): A notification for invoice send

Arguments
Type
