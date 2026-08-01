# AppReenableSyncWebhooks Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/apps/objects/app-reenable-sync-webhooks
Document type: ecommerce-business

AppReenableSyncWebhooks Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Re-enable sync webhooks for provided app. Can be used to manually re-enable sync webhooks for the app before the cooldown period ends.

Added in Saleor 3.21.

Requires the MANAGE_APPSpermission.

type AppReenableSyncWebhooks { app: App appErrors: [AppError!]! @deprecated errors: [AppError!]!}

Fields​

app
 ● 
App
​

App for which sync webhooks were re-enabled.

errors
 ● 
[AppError!]!
​

Show deprecatedHide deprecated

appErrors
 ● 
[AppError!]!
​
DEPRECATED
Use
errors
 field instead.

Returned By​

appReenableSyncWebhooks
 mutation
Fields
Returned By
