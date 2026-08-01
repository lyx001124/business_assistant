# AssignedVariantAttribute Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/attributes/objects/assigned-variant-attribute
Document type: ecommerce-business

AssignedVariantAttribute Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents assigned attribute to variant with variant selection attached.

type AssignedVariantAttribute { attribute: Attribute! variantSelection: Boolean!}

Fields​

attribute
 ● 
Attribute!
​

Attribute assigned to variant.

variantSelection
 ● 
Boolean!
​

Determines, whether assigned attribute is allowed for variant selection. Supported variant types for variant selection are: ['dropdown', 'boolean', 'swatch', 'numeric']

Member Of​

ProductType
 object
Fields
Member Of
