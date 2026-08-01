# checkoutCustomerNoteUpdate Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/mutations/checkout-customer-note-update
Document type: ecommerce-business

checkoutCustomerNoteUpdate Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Updates customer note in the existing checkout object.

Added in Saleor 3.21

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

checkoutCustomerNoteUpdate( customerNote: String! id: ID!): CheckoutCustomerNoteUpdate

Details

type CheckoutCustomerNoteUpdate { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Arguments​

customerNote
 ● 
String!
​

New customer note content.

id
 ● 
ID!
​

The checkout's ID.

Type​

CheckoutCustomerNoteUpdate
​

Updates customer note in the existing checkout object.

Added in Saleor 3.21

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

Arguments
Type
