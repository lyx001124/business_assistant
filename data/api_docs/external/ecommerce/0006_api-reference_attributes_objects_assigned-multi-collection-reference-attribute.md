# AssignedMultiCollectionReferenceAttribute Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/attributes/objects/assigned-multi-collection-reference-attribute
Document type: ecommerce-business

AssignedMultiCollectionReferenceAttribute Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents multi collection reference attribute.

Added in Saleor 3.22

type AssignedMultiCollectionReferenceAttribute implements AssignedAttribute { attribute: Attribute! value(limit: PositiveInt = 100): [Collection!]!}

Fields​

attribute
 ● 
Attribute!
​

Attribute assigned to an object.

value
 ● 
[Collection!]!
​

List of assigned collection references.

limit
 ● 
PositiveInt
​

Maximum number of referenced collections to return. Default is 100

Interfaces​

AssignedAttribute
​

Represents an attribute assigned to an object.

Added in Saleor 3.22
Fields
Interfaces
