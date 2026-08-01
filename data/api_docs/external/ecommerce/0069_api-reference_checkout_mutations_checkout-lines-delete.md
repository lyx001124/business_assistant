# checkoutLinesDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/mutations/checkout-lines-delete
Document type: ecommerce-business

checkoutLinesDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Deletes checkout lines.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

checkoutLinesDelete( id: ID linesIds: [ID!]! token: UUID): CheckoutLinesDelete

Details

type CheckoutLinesDelete { checkout: Checkout errors: [CheckoutError!]!}

Arguments​

id
 ● 
ID
​

The checkout's ID.

linesIds
 ● 
[ID!]!
​

A list of checkout lines.

Show deprecatedHide deprecated

token
 ● 
UUID
​
DEPRECATED
Use
id
 instead.
Checkout token.

Type​

CheckoutLinesDelete
​

Deletes checkout lines.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

Arguments
Type
