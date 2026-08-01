# AssignedMultiCategoryReferenceAttribute Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/attributes/objects/assigned-multi-category-reference-attribute
Document type: ecommerce-business

AssignedMultiCategoryReferenceAttribute Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents multi category reference attribute.

Added in Saleor 3.22

type AssignedMultiCategoryReferenceAttribute implements AssignedAttribute { attribute: Attribute! value(limit: PositiveInt = 100): [Category!]!}

Fields​

attribute
 ● 
Attribute!
​

Attribute assigned to an object.

value
 ● 
[Category!]!
​

List of assigned category references.

limit
 ● 
PositiveInt
​

Maximum number of referenced categories to return. Default is 100.

Interfaces​

AssignedAttribute
​

Represents an attribute assigned to an object.

Added in Saleor 3.22
Fields
Interfaces
