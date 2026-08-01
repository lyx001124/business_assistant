# OrderSettingsUpdateInput Input Type | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/orders/inputs/order-settings-update-input
Document type: ecommerce-business

OrderSettingsUpdateInput Input Type | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

input OrderSettingsUpdateInput { automaticallyConfirmAllNewOrders: Boolean automaticallyFulfillNonShippableGiftCard: Boolean}

Fields​

automaticallyConfirmAllNewOrders
 ● 
Boolean
​

When disabled, all new orders from checkout will be marked as unconfirmed. When enabled orders from checkout will become unfulfilled immediately. By default set to True

automaticallyFulfillNonShippableGiftCard
 ● 
Boolean
​

When enabled, all non-shippable gift card orders will be fulfilled automatically. By default set to True.

Member Of​

orderSettingsUpdate
 mutation
Fields
Member Of
