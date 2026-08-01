# CheckoutLineProblemInsufficientStock Object | Saleor Commerce Documentation

Source URL: https://docs.saleor.io/api-reference/checkout/objects/checkout-line-problem-insufficient-stock
Document type: ecommerce-business

CheckoutLineProblemInsufficientStock Object | Saleor Commerce Documentation

Skip to main content

 🔧 Let's build together. Join Saleor dev community on Discord.


 Join the community


 Copy for LLMOn this page
Indicates insufficient stock for a given checkout line.Placing the order will not be possible until solving this problem.

type CheckoutLineProblemInsufficientStock { availableQuantity: Int line: CheckoutLine! variant: ProductVariant!}

Fields​

availableQuantity
 ● 
Int
​

Available quantity of a variant.

line
 ● 
CheckoutLine!
​

The line that has variant with insufficient stock.

variant
 ● 
ProductVariant!
​

The variant with insufficient stock.

Implemented By​

CheckoutLineProblem
 union ● 
CheckoutProblem
 union
Fields
Implemented By
