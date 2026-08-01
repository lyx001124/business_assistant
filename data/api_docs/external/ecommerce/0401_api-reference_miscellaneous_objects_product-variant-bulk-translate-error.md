# ProductVariantBulkTranslateError Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/product-variant-bulk-translate-error
Document type: ecommerce-business

ProductVariantBulkTranslateError Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type ProductVariantBulkTranslateError { path: String message: String code: ProductVariantTranslateErrorCode!}

Fields​

path
 ● 
String
​

Path to field that caused the error. A value of
null
 indicates that the error isn't associated with a particular field.

message
 ● 
String
​

The error message.

code
 ● 
ProductVariantTranslateErrorCode!
​

The error code.

Member Of​

ProductVariantBulkTranslate
 object ● 
ProductVariantBulkTranslateResult
 object
Fields
Member Of
