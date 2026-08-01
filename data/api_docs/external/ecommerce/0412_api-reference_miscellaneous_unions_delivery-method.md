# DeliveryMethod Union | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/unions/delivery-method
Document type: ecommerce-business

DeliveryMethod Union | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents a delivery method chosen for the checkout.
Warehouse
 type is used when checkout is marked as "click and collect" and
ShippingMethod
 otherwise.

union DeliveryMethod = Warehouse | ShippingMethod

Possible types​

Warehouse
​

Represents warehouse.

ShippingMethod
​

Shipping methods that can be used as means of shipping for orders and checkouts.

Member Of​

Checkout
 object ● 
Order
 object
Possible types
Member Of
