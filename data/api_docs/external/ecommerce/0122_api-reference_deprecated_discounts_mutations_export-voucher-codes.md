# exportVoucherCodes Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/mutations/export-voucher-codes
Document type: ecommerce-business

exportVoucherCodes Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Export functionality is deprecated and will be removed. All data can be fetched via the GraphQL API and parsed into the desired format by apps or external tools.

Export voucher codes to csv/xlsx file.

Added in Saleor 3.18.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CODE_EXPORT_COMPLETED (async): A notification for the exported file.

exportVoucherCodes( input: ExportVoucherCodesInput!): ExportVoucherCodes @deprecated

Details

type ExportVoucherCodes { exportFile: ExportFile errors: [ExportError!]!}

Arguments​

input
 ● 
ExportVoucherCodesInput!
​

Fields required to export voucher codes.

Type​

ExportVoucherCodes
​

Export voucher codes to csv/xlsx file.

Added in Saleor 3.18.

Requires the MANAGE_DISCOUNTSpermission.

Triggers the following webhook events:

VOUCHER_CODE_EXPORT_COMPLETED (async): A notification for the exported file.

Arguments
Type
