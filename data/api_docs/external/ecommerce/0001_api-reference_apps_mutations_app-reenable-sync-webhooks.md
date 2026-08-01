# appReenableSyncWebhooks Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/apps/mutations/app-reenable-sync-webhooks
Document type: ecommerce-business

appReenableSyncWebhooks Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Re-enable sync webhooks for provided app. Can be used to manually re-enable sync webhooks for the app before the cooldown period ends.

Added in Saleor 3.21.

Requires the MANAGE_APPSpermission.

appReenableSyncWebhooks( appId: ID!): AppReenableSyncWebhooks

Details

type AppReenableSyncWebhooks { app: App appErrors: [AppError!]! @deprecated errors: [AppError!]!}

Arguments​

appId
 ● 
ID!
​

The app ID to re-enable sync webhooks for.

Type​

AppReenableSyncWebhooks
​

Re-enable sync webhooks for provided app. Can be used to manually re-enable sync webhooks for the app before the cooldown period ends.

Added in Saleor 3.21.

Requires the MANAGE_APPSpermission.
Arguments
Type
