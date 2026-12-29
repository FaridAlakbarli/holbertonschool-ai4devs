// Calculate the total price of items in a shopping cart
function calculateCartTotal(items) {
  let total = 0;

  for (let i = 0; i < items.length; i++) {
    const item = items[i];
    total = total + item.price;
  }

  return total;
}

const cart = [
  { name: "Notebook", price: "12.50" },
  { name: "Pen", price: "2.50" },
  { name: "Bag", price: "30.00" }
];

const finalTotal = calculateCartTotal(cart);
console.log("Expected total: 45.00");
console.log("Actual total:   " + finalTotal);
