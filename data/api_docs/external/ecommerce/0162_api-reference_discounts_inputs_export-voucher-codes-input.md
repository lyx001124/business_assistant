# ExportVoucherCodesInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/inputs/export-voucher-codes-input
Document type: ecommerce-business

ExportVoucherCodesInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input ExportVoucherCodesInput { voucherId: ID ids: [ID!] fileType: FileTypesEnum!}

Fields​

voucherId
 ● 
ID
​

The ID of the voucher. If provided, exports all codes belonging to the voucher.

ids
 ● 
[ID!]
​

List of voucher code IDs to export.

fileType
 ● 
FileTypesEnum!
​

Type of exported file.

Member Of​

exportVoucherCodes
 mutation
Fields
Member Of
