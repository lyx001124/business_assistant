# VoucherCodeBulkDeleteError Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/voucher-code-bulk-delete-error
Document type: ecommerce-business

VoucherCodeBulkDeleteError Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type VoucherCodeBulkDeleteError { path: String message: String code: VoucherCodeBulkDeleteErrorCode! voucherCodes: [ID!]}

Fields​

path
 ● 
String
​

Path to field that caused the error. A value of
null
 indicates that the error isn't associated with a particular field.

message
 ● 
String
​

The error message.

code
 ● 
VoucherCodeBulkDeleteErrorCode!
​

The error code.

voucherCodes
 ● 
[ID!]
​

List of voucher codes which causes the error.

Member Of​

VoucherCodeBulkDelete
 object
Fields
Member Of
