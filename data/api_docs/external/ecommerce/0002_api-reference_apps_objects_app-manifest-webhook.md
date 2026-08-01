# AppManifestWebhook Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/apps/objects/app-manifest-webhook
Document type: ecommerce-business

AppManifestWebhook Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
No description

type AppManifestWebhook { name: String! asyncEvents: [WebhookEventTypeAsyncEnum!] syncEvents: [WebhookEventTypeSyncEnum!] query: String! targetUrl: String!}

Fields​

name
 ● 
String!
​

The name of the webhook.

asyncEvents
 ● 
[WebhookEventTypeAsyncEnum!]
​

The asynchronous events that webhook wants to subscribe.

syncEvents
 ● 
[WebhookEventTypeSyncEnum!]
​

The synchronous events that webhook wants to subscribe.

query
 ● 
String!
​

Subscription query of a webhook

targetUrl
 ● 
String!
​

The url to receive the payload.

Member Of​

Manifest
 object
Fields
Member Of
