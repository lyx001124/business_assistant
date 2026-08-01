# OrderDiscount Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/order-discount
Document type: ecommerce-business

OrderDiscount Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Contains all details related to the applied discount to the order.

type OrderDiscount implements Node { id: ID! type: OrderDiscountType! name: String translatedName: String valueType: DiscountValueTypeEnum! value: PositiveDecimal! reason: String amount: Money! @deprecated total: Money!}

Fields​

id
 ● 
ID!
​

The ID of discount applied.

type
 ● 
OrderDiscountType!
​

The type of applied discount: Sale, Voucher or Manual.

name
 ● 
String
​

The name of applied discount.

translatedName
 ● 
String
​

Translated name of the applied discount.

valueType
 ● 
DiscountValueTypeEnum!
​

Type of the discount: fixed or percent

value
 ● 
PositiveDecimal!
​

Value of the discount. Can store fixed value or percent value

reason
 ● 
String
​

Explanation for the applied discount.

Requires the MANAGE_ORDERSpermission.

total
 ● 
Money!
​

The amount of discount applied to the order.

Added in Saleor 3.21
Show deprecatedHide deprecated

amount
 ● 
Money!
​
DEPRECATED
Use
total
 instead.
Returns amount of discount.

Interfaces​

Node
​

An object with an ID

Member Of​

Order
 object
Fields
Interfaces
Member Of
