# exportProducts Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/products/mutations/export-products
Document type: ecommerce-business

exportProducts Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Export functionality is deprecated and will be removed. All data can be fetched via the GraphQL API and parsed into the desired format by apps or external tools.

Export products to csv file.

Requires the MANAGE_PRODUCTSpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for the exported file.

PRODUCT_EXPORT_COMPLETED (async): A notification for the exported file.

exportProducts( input: ExportProductsInput!): ExportProducts @deprecated

Details

type ExportProducts { exportFile: ExportFile exportErrors: [ExportError!]! @deprecated errors: [ExportError!]!}

Arguments​

input
 ● 
ExportProductsInput!
​

Fields required to export product data.

Type​

ExportProducts
​

Export products to csv file.

Requires the MANAGE_PRODUCTSpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for the exported file.

PRODUCT_EXPORT_COMPLETED (async): A notification for the exported file.

Arguments
Type
