# sale Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/discounts/queries/sale
Document type: ecommerce-business

sale Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use the
promotion
 query instead.

Look up a sale by ID.

Requires the MANAGE_DISCOUNTSpermission.

sale( id: ID! channel: String): Sale @deprecated

Details

type Sale implements Node, ObjectWithMetadata { id: ID! privateMetadata: [MetadataItem!]! privateMetafield( key: String! ): String privateMetafields( keys: [String!] ): Metadata metadata: [MetadataItem!]! metafield( key: String! ): String metafields( keys: [String!] ): Metadata name: String! type: SaleType! startDate: DateTime! endDate: DateTime created: DateTime! updatedAt: DateTime! categories( before: String after: String first: Int last: Int ): CategoryCountableConnection collections( before: String after: String first: Int last: Int ): CollectionCountableConnection products( before: String after: String first: Int last: Int ): ProductCountableConnection variants( before: String after: String first: Int last: Int ): ProductVariantCountableConnection translation( languageCode: LanguageCodeEnum! ): SaleTranslation channelListings: [SaleChannelListing!] discountValue: Float currency: String}

Arguments​

id
 ● 
ID!
​

ID of the sale.

channel
 ● 
String
​

Slug of a channel for which the data should be returned.

Type​

Sale
​

Sales allow creating discounts for categories, collections or products and are visible to all the customers.

DEPRECATED: this type will be removed. Use
Promotion
 type instead.
Arguments
Type
