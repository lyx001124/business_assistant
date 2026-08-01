# promotion Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/queries/promotion
Document type: ecommerce-business

promotion Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Look up a promotion by ID.

Requires the MANAGE_DISCOUNTSpermission.

promotion( id: ID!): Promotion

Details

type Promotion implements Node, ObjectWithMetadata { id: ID! privateMetadata: [MetadataItem!]! privateMetafield( key: String! ): String privateMetafields( keys: [String!] ): Metadata metadata: [MetadataItem!]! metafield( key: String! ): String metafields( keys: [String!] ): Metadata name: String! type: PromotionTypeEnum description: JSON startDate: DateTime! endDate: DateTime createdAt: DateTime! updatedAt: DateTime! rules: [PromotionRule!] translation( languageCode: LanguageCodeEnum! ): PromotionTranslation events: [PromotionEvent!]}

Arguments​

id
 ● 
ID!
​

ID of the promotion.

Type​

Promotion
​

Represents the promotion that allow creating discounts based on given conditions, and is visible to all the customers.
Arguments
Type
