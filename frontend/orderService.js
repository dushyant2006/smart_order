const _ = require("lodash");

function groupOrders(orders) {
    return _.groupBy(orders, "product");
}

function calculateQuantity(orders) {
    return _.sumBy(orders, "quantity");
}

function sortOrders(orders) {
    return _.sortBy(orders, "product");
}

module.exports = {
    groupOrders,
    calculateQuantity,
    sortOrders
};
