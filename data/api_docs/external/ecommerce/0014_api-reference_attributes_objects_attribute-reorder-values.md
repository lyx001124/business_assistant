# AttributeReorderValues Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/attributes/objects/attribute-reorder-values
Document type: ecommerce-business

AttributeReorderValues Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Reorder the values of an attribute.

Requires the MANAGE_PRODUCT_TYPES_AND_ATTRIBUTESpermission.

Triggers the following webhook events:

ATTRIBUTE_VALUE_UPDATED (async): An attribute value was updated.

ATTRIBUTE_UPDATED (async): An attribute was updated.

type AttributeReorderValues { attribute: Attribute attributeErrors: [AttributeError!]! @deprecated errors: [AttributeError!]!}

Fields​

attribute
 ● 
Attribute
​

Attribute from which values are reordered.

errors
 ● 
[AttributeError!]!
​

Show deprecatedHide deprecated

attributeErrors
 ● 
[AttributeError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

attributeReorderValues
 mutation
Fields
Returned By
