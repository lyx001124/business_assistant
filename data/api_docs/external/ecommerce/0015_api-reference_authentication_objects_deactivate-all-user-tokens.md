# DeactivateAllUserTokens Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/authentication/objects/deactivate-all-user-tokens
Document type: ecommerce-business

DeactivateAllUserTokens Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deactivate all JWT tokens of the currently authenticated user.

Requires the AUTHENTICATED_USERpermission.

type DeactivateAllUserTokens { accountErrors: [AccountError!]! @deprecated errors: [AccountError!]!}

Fields​

errors
 ● 
[AccountError!]!
​

Show deprecatedHide deprecated

accountErrors
 ● 
[AccountError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

tokensDeactivateAll
 mutation
Fields
Returned By
