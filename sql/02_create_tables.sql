
USE food_delivery;

create table restaurants
(
    restaurant_id int           not null
        primary key,
    name          varchar(64)   not null,
    city          varchar(25)   not null,
    cuisine       varchar(25)   not null,
    commission    decimal(5, 2) not null
);

create table menu_items
(
    item_id       int           not null
        primary key,
    restaurant_id int           not null,
    item_name     varchar(25)   not null,
    category      varchar(25)   not null,
    price         decimal(6, 2) not null,
    constraint menu_items_restaurants_restaurant_id_fk
        foreign key (restaurant_id) references restaurants (restaurant_id)
);

create table customers
(
    customer_id       int          not null
        primary key,
    first_name        varchar(15)  not null,
    last_name         varchar(25)  not null,
    email             varchar(225) not null,
    city              varchar(25)  not null,
    registration_date date         null,
    constraint customers_email_unique
        unique (email)
);

create table couriers
(
    courier_id int         not null
        primary key,
    first_name varchar(15) not null,
    last_name  varchar(25) not null,
    vehicle    varchar(20) not null,
    hire_date  date        not null
);

create table orders
(
    order_id         int  not null
        primary key,
    customer_id      int  not null,
    restaurant_id    int  not null,
    courier_id       int  not null,
    order_date       date null,
    delivery_fee     int  not null,
    delivery_minutes int  null,
    rating           int  null,

    constraint orders_couriers__fk
        foreign key (courier_id) references couriers (courier_id),
    constraint orders_customers__fk
        foreign key (customer_id) references customers (customer_id),
    constraint orders_restaurants__fk
        foreign key (restaurant_id) references restaurants (restaurant_id),
    constraint orders_rating_check
        check (rating BETWEEN 1 AND 5)
);

create table order_items
(
    order_item_id int not null
        primary key,
    order_id      int not null,
    item_id       int not null,
    quantity      int not null,
    constraint order_items_menu_itms__fk
        foreign key (item_id) references menu_items (item_id),
    constraint order_items_orders__fk
        foreign key (order_id) references orders (order_id),
    constraint order_items_quantity_check
        check (quantity > 0)
);





