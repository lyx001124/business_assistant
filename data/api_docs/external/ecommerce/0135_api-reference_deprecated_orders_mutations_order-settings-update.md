# orderSettingsUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/orders/mutations/order-settings-update
Document type: ecommerce-business

orderSettingsUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
channelUpdate
 mutation instead.

Update shop order settings across all channels. Returns
orderSettings
 for the first
channel
 in alphabetical order.

Requires the MANAGE_ORDERSpermission.

orderSettingsUpdate( input: OrderSettingsUpdateInput!): OrderSettingsUpdate @deprecated

Details

type OrderSettingsUpdate { orderSettings: OrderSettings orderSettingsErrors: [OrderSettingsError!]! @deprecated errors: [OrderSettingsError!]!}

Arguments​

input
 ● 
OrderSettingsUpdateInput!
​

Fields required to update shop order settings.

Type​

OrderSettingsUpdate
​

Update shop order settings across all channels. Returns
orderSettings
 for the first
channel
 in alphabetical order.

Requires the MANAGE_ORDERSpermission.
Arguments
Type
