package com.smartorder;

import com.google.gson.Gson;

public class OrderProcessor {

    public static void main(String[] args) {

        Order order = new Order(
            101,
            "Laptop",
            2,
            45000
        );

        Gson gson = new Gson();

        String json = gson.toJson(order);

        System.out.println("SmartOrder Processor");
        System.out.println("Order: " + json);
        System.out.println(
            "Total: " + order.calculateTotal()
        );
    }
}
