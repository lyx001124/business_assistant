# attributeReorderValues Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/attributes/mutations/attribute-reorder-values
Document type: ecommerce-business

attributeReorderValues Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Reorder the values of an attribute.

Requires the MANAGE_PRODUCT_TYPES_AND_ATTRIBUTESpermission.

Triggers the following webhook events:

ATTRIBUTE_VALUE_UPDATED (async): An attribute value was updated.

ATTRIBUTE_UPDATED (async): An attribute was updated.

attributeReorderValues( attributeId: ID! moves: [ReorderInput!]!): AttributeReorderValues

Details

type AttributeReorderValues { attribute: Attribute attributeErrors: [AttributeError!]! @deprecated errors: [AttributeError!]!}

Arguments​

attributeId
 ● 
ID!
​

ID of an attribute.

moves
 ● 
[ReorderInput!]!
​

The list of reordering operations for given attribute values.

Type​

AttributeReorderValues
​

Reorder the values of an attribute.

Requires the MANAGE_PRODUCT_TYPES_AND_ATTRIBUTESpermission.

Triggers the following webhook events:

ATTRIBUTE_VALUE_UPDATED (async): An attribute value was updated.

ATTRIBUTE_UPDATED (async): An attribute was updated.

Arguments
Type
