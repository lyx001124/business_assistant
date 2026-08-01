# MarkAsPaidStrategyEnum Enum | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/enums/mark-as-paid-strategy-enum
Document type: ecommerce-business

MarkAsPaidStrategyEnum Enum | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Determine the mark as paid strategy for the channel.

TRANSACTION_FLOW - new orders marked as paid will receive a

TransactionItem
 object, that will cover the
order.total
.

PAYMENT_FLOW - new orders marked as paid will receive a

Payment
 object, that will cover the
order.total
.

Values​

TRANSACTION_FLOW
​

PAYMENT_FLOW
​

Member Of​

OrderSettings
 object ● 
OrderSettingsInput
 input
Values
Member Of
