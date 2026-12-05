const service = require("./orderService");

const orders = [
    { id: 1, product: "Laptop", quantity: 2 },
    { id: 2, product: "Keyboard", quantity: 4 },
    { id: 3, product: "Laptop", quantity: 1 }
];

console.log("SmartOrder Client");

console.log(
    "Grouped orders:",
    service.groupOrders(orders)
);

console.log(
    "Total quantity:",
    service.calculateQuantity(orders)
);

console.log(
    "Sorted orders:",
    service.sortOrders(orders)
);
