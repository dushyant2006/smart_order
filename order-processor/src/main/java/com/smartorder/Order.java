package com.smartorder;

public class Order {

    private int id;
    private String product;
    private int quantity;
    private double price;

    public Order(
        int id,
        String product,
        int quantity,
        double price
    ) {
        this.id = id;
        this.product = product;
        this.quantity = quantity;
        this.price = price;
    }

    public double calculateTotal() {
        return quantity * price;
    }

    public String getProduct() {
        return product;
    }
}
