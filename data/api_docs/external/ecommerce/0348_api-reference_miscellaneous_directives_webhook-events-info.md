# webhookEventsInfo Directive | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/directives/webhook-events-info
Document type: ecommerce-business

webhookEventsInfo Directive | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Webhook events triggered by a specific location.

directive @webhookEventsInfo( asyncEvents: [WebhookEventTypeAsyncEnum!]! syncEvents: [WebhookEventTypeSyncEnum!]!) on FIELD | FIELD_DEFINITION | INPUT_OBJECT | OBJECT

Arguments​

asyncEvents
 ● 
[WebhookEventTypeAsyncEnum!]!
​

List of asynchronous webhook events triggered by a specific location.

syncEvents
 ● 
[WebhookEventTypeSyncEnum!]!
​

List of synchronous webhook events triggered by a specific location.
Arguments
