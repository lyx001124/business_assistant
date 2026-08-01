# webhookEvents Query | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/webhooks/queries/webhook-events
Document type: ecommerce-business

webhookEvents Query | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
WebhookEventTypeAsyncEnum
 and
WebhookEventTypeSyncEnum
 to get available event types.

List of all available webhook events.

Requires the MANAGE_APPSpermission.

webhookEvents: [WebhookEvent!] @deprecated

Details

type WebhookEvent { name: String! eventType: WebhookEventTypeEnum!}

Type​

WebhookEvent
​

Webhook event.
Type
