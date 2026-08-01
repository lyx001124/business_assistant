# OrderGrantedRefundLine Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/miscellaneous/objects/order-granted-refund-line
Document type: ecommerce-business

OrderGrantedRefundLine Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Represents granted refund line.

type OrderGrantedRefundLine { id: ID! quantity: Int! orderLine: OrderLine! reason: String}

Fields​

id
 ● 
ID!
​

quantity
 ● 
Int!
​

Number of items to refund.

orderLine
 ● 
OrderLine!
​

Line of the order associated with this granted refund.

reason
 ● 
String
​

Reason for refunding the line.

Member Of​

OrderGrantedRefund
 object
Fields
Member Of
