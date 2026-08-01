# PromotionRule Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/discounts/objects/promotion-rule
Document type: ecommerce-business

PromotionRule Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents the promotion rule that specifies the conditions that must be met to apply the promotion discount.

type PromotionRule implements Node { id: ID! name: String description: JSON promotion: Promotion channels: [Channel!] rewardValue: PositiveDecimal rewardValueType: RewardValueTypeEnum predicateType: PromotionTypeEnum cataloguePredicate: JSON orderPredicate: JSON rewardType: RewardTypeEnum translation(languageCode: LanguageCodeEnum!): PromotionRuleTranslation giftIds: [ID!] giftsLimit: Int}

Fields​

id
 ● 
ID!
​

name
 ● 
String
​

Name of the promotion rule.

description
 ● 
JSON
​

Description of the promotion rule.

promotion
 ● 
Promotion
​

Promotion to which the rule belongs.

channels
 ● 
[Channel!]
​

List of channels where the rule applies.

Requires one of the following permissions: AUTHENTICATED_APPAUTHENTICATED_STAFF_USER

rewardValue
 ● 
PositiveDecimal
​

The reward value of the promotion rule. Defines the discount value applied when the rule conditions are met.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

rewardValueType
 ● 
RewardValueTypeEnum
​

The type of reward value of the promotion rule.

predicateType
 ● 
PromotionTypeEnum
​

The type of the predicate that must be met to apply the reward.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

cataloguePredicate
 ● 
JSON
​

The catalogue predicate that must be met to apply the rule reward.

orderPredicate
 ● 
JSON
​

The checkout/order predicate that must be met to apply the rule reward.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

rewardType
 ● 
RewardTypeEnum
​

The reward type of the promotion rule.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

translation
 ● 
PromotionRuleTranslation
​

Returns translated promotion rule fields for the given language code.

languageCode
 ● 
LanguageCodeEnum!
​

A language code to return the translation for promotion rule.

giftIds
 ● 
[ID!]
​

Product variant IDs available as a gift to choose.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

giftsLimit
 ● 
Int
​

Defines the maximum number of gifts to choose from the gifts list.

Added in Saleor 3.19
This API is currently in Feature Preview and can be subject to changes at later point.

Interfaces​

Node
​

An object with an ID

Member Of​

Promotion
 object ● 
PromotionRuleCreate
 object ● 
PromotionRuleCreated
 object ● 
PromotionRuleDelete
 object ● 
PromotionRuleDeleted
 object ● 
PromotionRuleTranslate
 object ● 
PromotionRuleUpdate
 object ● 
PromotionRuleUpdated
 object
Fields
Interfaces
Member Of
