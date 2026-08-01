# checkoutLineDelete Mutation | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/deprecated/checkout/mutations/checkout-line-delete
Document type: ecommerce-business

checkoutLineDelete Mutation | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this pageDEPRECATED
Use
checkoutLinesDelete
 instead.

Deletes a CheckoutLine.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

checkoutLineDelete( checkoutId: ID id: ID lineId: ID token: UUID): CheckoutLineDelete @deprecated

Details

type CheckoutLineDelete { checkout: Checkout checkoutErrors: [CheckoutError!]! @deprecated errors: [CheckoutError!]!}

Arguments​

id
 ● 
ID
​

The checkout's ID.

lineId
 ● 
ID
​

ID of the checkout line to delete.

Show deprecatedHide deprecated

checkoutId
 ● 
ID
​
DEPRECATED
Use
id
 instead.
The ID of the checkout.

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

CheckoutLineDelete
​

Deletes a CheckoutLine.

Triggers the following webhook events:

CHECKOUT_UPDATED (async): A checkout was updated.

Arguments
Type
