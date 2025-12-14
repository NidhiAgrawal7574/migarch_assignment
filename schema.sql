create database if not exists migarch;
use migarch;

create table if not exists users(
    id int auto_increment primary key,
    name varchar(100) not null,
    email varchar(120) unique not null,
    password varchar(255) not  null,
    created_at timestamp default current_timestamp
);