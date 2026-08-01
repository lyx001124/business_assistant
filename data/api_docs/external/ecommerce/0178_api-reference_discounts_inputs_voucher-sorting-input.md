# VoucherSortingInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/inputs/voucher-sorting-input
Document type: ecommerce-business

VoucherSortingInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input VoucherSortingInput { direction: OrderDirection! channel: String @deprecated field: VoucherSortField!}

Fields​

direction
 ● 
OrderDirection!
​

Specifies the direction in which to sort vouchers.

field
 ● 
VoucherSortField!
​

Sort vouchers by the selected field.

Show deprecatedHide deprecated

channel
 ● 
String
​
DEPRECATED
Use root-level channel argument instead.
Specifies the channel in which to sort the data.

Member Of​

vouchers
 query
Fields
Member Of
