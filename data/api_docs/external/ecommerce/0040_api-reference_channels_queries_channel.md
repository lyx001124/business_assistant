# channel Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/channels/queries/channel
Document type: ecommerce-business

channel Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Look up a channel by ID or slug.

channel( id: ID slug: String): Channel

Details

type Channel implements Node, ObjectWithMetadata { id: ID! privateMetadata: [MetadataItem!]! privateMetafield( key: String! ): String privateMetafields( keys: [String!] ): Metadata metadata: [MetadataItem!]! metafield( key: String! ): String metafields( keys: [String!] ): Metadata slug: String! name: String! isActive: Boolean! currencyCode: String! hasOrders: Boolean! defaultCountry: CountryDisplay! warehouses: [Warehouse!]! countries: [CountryDisplay!] availableShippingMethodsPerCountry( countries: [CountryCode!] ): [ShippingMethodsPerCountry!] stockSettings: StockSettings! orderSettings: OrderSettings! checkoutSettings: CheckoutSettings! paymentSettings: PaymentSettings! taxConfiguration: TaxConfiguration!}

Arguments​

id
 ● 
ID
​

ID of the channel.

slug
 ● 
String
​

Slug of the channel.

Type​

Channel
​

Represents channel.
Arguments
Type
