# ExportGiftCards Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/gift-cards/objects/export-gift-cards
Document type: ecommerce-business

ExportGiftCards Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Export gift cards to csv file.

Requires the MANAGE_GIFT_CARDpermission.

Triggers the following webhook events:

NOTIFY_USER (async): A notification for the exported file.

GIFT_CARD_EXPORT_COMPLETED (async): A notification for the exported file.

type ExportGiftCards { exportFile: ExportFile errors: [ExportError!]!}

Fields​

exportFile
 ● 
ExportFile
​

The newly created export file job which is responsible for export data.

errors
 ● 
[ExportError!]!
​

Returned By​

exportGiftCards
 mutation
Fields
Returned By
