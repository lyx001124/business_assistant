# exportGiftCards Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/gift-cards/mutations/export-gift-cards
Document type: ecommerce-business

exportGiftCards Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Export functionality is deprecated and will be removed. All data can be fetched via the GraphQL API and parsed into the desired format by apps or external tools.

Export gift cards to csv file.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for the exported file.

GIFT_CARD_EXPORT_COMPLETED (async): A notification for the exported file.

exportGiftCards( input: ExportGiftCardsInput!): ExportGiftCards @deprecated

Details

type ExportGiftCards { exportFile: ExportFile errors: [ExportError!]!}

Arguments​

input
 ● 
ExportGiftCardsInput!
​

Fields required to export gift cards data.

Type​

ExportGiftCards
​

Export gift cards to csv file.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for the exported file.

GIFT_CARD_EXPORT_COMPLETED (async): A notification for the exported file.

Arguments
Type
