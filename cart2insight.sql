
CREATE DATABASE IF NOT EXISTS cart_insight;

USE cart_insight;

CREATE TABLE olist_customers_dataset(
   #Row_Num int auto_increment,
   customer_id VARCHAR(50) NOT NULL PRIMARY KEY,
   customer_unique_id VARCHAR(50) UNIQUE,
   customer_zip_code_prefix INT,
   customer_city varchar(50),
   customer_state varchar(15)
   );
   
   select * from olist_customers_dataset;
   
   use cart_insight;
   
   CREATE TABLE olist_orders_dataset(
   order_id VARCHAR(50) NOT NULL PRIMARY KEY,
   customer_id VARCHAR(50)  NOT NULL,
   order_status VARCHAolist_customers_datasetolist_orders_dataset(20),
   order_purchase_timestamp DATE,
   order_approved_at DATE NOT NULL,
   order_delivered_carrier_date DATE NOT NULL,
   order_delivered_customer_date DATE NOT NULL,
   order_estimated_delivery_date DATE NOT NULL
   );
   
   select * from olist_orders_dataset;
   
   use cart_insight;
   
   CREATE TABLE  olist_order_items_dataset(
   order_id VARCHAR(50) NOT NULL PRIMARY KEY,
   order_item_id INT,
   product_id VARCHAR(50) NOT NULL,
   seller_id VARCHAR(50) NOT NULL,
   shipping_limit_date DATE,
   price INT,
   freight_value int
   );
   
   select * from olist_order_items_dataset;
   
   use cart_insight;
   
   CREATE TABLE olist_order_payments_dataset(
   order_id VARCHAR(50) NOT NULL PRIMARY KEY,
   payment_sequential INT,
   payment_type VARCHAR(20),
   payment_installments INT,
   payment_value FLOAT
   );
   
   select * from olist_order_payments_dataset;
   
   ALTER TABLE olist_order_items_dataset
   MODIFY COLUMN price  FLOAT;
   
   DESCRIBE olist_order_items_dataset;
   
   ALTER TABLE olist_order_items_dataset
   MODIFY COLUMN freight_value FLOAT;
   
   DESCRIBE olist_order_items_dataset;
   commit;
   
 
 USE cart_insight;
   
   CREATE TABLE olist_order_reviews_dataset(
   review_id VARCHAR(50) NOT NULL,
   order_id VARCHAR(50) NOT NULL PRIMARY KEY,
   review_score INT,
   review_creation_date DATE,
   review_answer_timestamp DATE
   );
   
   select * from olist_order_reviews_dataset;
   commit;
   
   USE cart_insight;
   
   CREATE TABLE olist_products_dataset(
   product_id VARCHAR(50) olist_products_datasetNOT NULL PRIMARY KEY,
   product_category_name VARCHAR(50) NOT NULL,
   product_name_lenght FLOAT NOT NULL,
   product_description_lenght FLOAT NOT NULL,
   product_photos_qty FLOAT NOT NULL,
   product_weight_g FLOAT NOT NULL,
   product_length_cm FLOAT NOT NULL,
   product_height_cm FLOAT NOT NULL,
   product_width_cm FLOAT NOT NULL
   );
   select * from olist_products_dataset;
   
   commit;
   
   USE cart_insight;
   
   CREATE TABLE product_category_name_translation(
   product_category_name VARCHAR(50) PRIMARY KEY,
   product_category_name_english VARCHAR(50)
   );
   
   select * from product_category_name_translation;
   
   USE 	cart_insight;
   
   CREATE TABLE olist_sellers_dataset(
   seller_id VARCHAR(50)  PRIMARY KEY,
   seller_zip_code_prefix INT,
   seller_city VARCHAR(50),
   seller_state VARCHAR(20)
   );
   olist_customers_dataset
   
   select * from olist_sellers_dataset;
   
   USE cart_insight;
   
   CREATE TABLE olist_geolocation_dataset(
   geolocation_zip_code_prefix INT UNIQUE,
   geolocation_lat FLOAT UNIQUE,
   geolocation_lng FLOAT Uolist_customers_datasetolist_order_items_datasetNIQUE,
   geolocation_city VARCHAR(30)
   );
   
   select * from olist_geolocation_dataset;
   
   ALTER TABLE olist_geolocation_dataset
   ADD COLUMN geolocation_state VARCHAR(30);
   
   COMMIT;
   
   
   
   use cart_insight;
   
   select * from olist_cust
   
   DROP TABLE cart_insight.olist_customers_datasetolist_customers_dataset.csv;
   
   
use cart_insight;

select * from olist_customers_dataset;

DESCRIBE olist_customers_dataset;

use cart_insight;

ALTER TABLE olist_customers_dataset DROP INDEX customer_unique_id;

describe olist_customers_dataset;
commit;

select count(*) as countof from olist_customers_dataset;

describe olist_orders_dataset;

select count(*)  as countrows from olist_orders_dataset;


describe olist_order_items_dataset;

alter table olist_order_items_dataset drop primary key;

desc olist_order_items_dataset;



select * from olist_orders_dataset;

select count(*) as counrows from olist_order_items_dataset;

select *  from olist_order_items_dataset;

describe olist_order_payments_dataset;

alter table olist_order_payments_dataset drop primary key;
*
describe olist_order_payments_dataset;

select count(*) as countrow from olist_order_payments_dataset;

select * from olist_order_payments_dataset;

describe olist_order_reviews_dataset;
select count(*) as countof from olist_order_reviews_dataset;

select * from olist_order_reviews_dataset;

describe olist_products_dataset;

alter table olist_products_dataset drop primary key;


alter table olist_order_reviews_dataset drop primary key;

select count(*) as countof from olist_products_dataset;

select * from olist_order_reviews_dataset;

alter table product_category_name_translation drop primary key;

describe product_category_name_translation;


select count(*) as countof from product_category_name_translation;




select * from product_category_name_translation;

describe olist_sellers_dataset;

alter table olist_sellers_dataset drop primary key;

select * from olist_geolocation_dataset;

describe olist_geolocation_dataset;

alter table olist_geolocation_dataset drop index geolocation_zip_code_prefix;

alter table olist_geolocation_dataset drop index geolocation_lat;

alter table olist_geolocation_dataset drop index geolocation_lng;


select * from olist_sellers_datasetolist_geolocation_dataset;

set unique_checks = 0;

desc olist_order_payments_dataset;

set foreign_key_checks = 0;

SELECT
    CONSTRAINT_NAME,
    TABLE_NAME,
    COLUMN_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'cart_insight'
AND TABLE_NAME = 'olist_customers_dataset'
AND REFERENCED_TABLE_NAME IS NOT NULL;

ALTER TABLE olist_order_payments_dataset
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_1,
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_2,
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_3,
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_4,
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_5,
DROP FOREIGN KEY olist_order_payments_dataset_ibfk_6;

desc olist_order_reviews_dataset;

set unique_checks = 0;

set foreign_key_checks = 0;

alter table olist_order_reviews_dataset add constraint primary key(review_id);

alter table olist_order_reviews_dataset add constraint foreign key(order_id) references olist_orders_dataset(order_id);

desc olist_order_reviews_dataset;

use cart_insight;

alter table olist_sellers_dataset add constraint primary key(seller_id);
  
desc olist_sellers_dataset;

alter table olist_geolocation_dataset add constraint primary key(geolocation_zip_code_prefix);

desc  olist_geolocation_dataset;

set foreign_key_checks = 0;

desc olist_order_reviews_dataset;

alter table olist_order_items_dataset add constraint foreign key(product_id) references olist_products_dastaset(product_id);

alter table olist_order_items_dataset add constraint foreign key(order_id) references olist_order_reviews_dataset(order_id);

alter table olist_order_items_dataset add constraint foreign key(seller_id) references olist_sellers_dataset(seller_id);

desc olist_order_items_dataset;

select * from olist_geolocation_dataset;

alter table olist_geolocation_dataset add  primary key(geolocation_zip_code_prefix);


CREATE TABLE payments_temp AS
SELECT *
FROM (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY payment_sequential
               ORDER BY order_id
           ) AS rn
    FROM olist_order_payments_dataset
) AS temp
WHERE rn = 1;
 

ALTER TABLE payments_temp
DROP COLUMN rn;

TRUNCATE TABLE olist_order_payments_dataset;

INSERT INTO olist_order_payments_dataset
SELECT * FROM payments_temp;

DROP TABLE payments_temp;

ALTER TABLE olist_order_payments_dataset
ADD PRIMARY KEY (payment_sequential);

desc olist_order_payments_dataset;

desc olist_customers_dataset;

desc olist_geolocation_dataset;

desc olist_order_reviews_dataset;

desc olist_geolocation_dataset;


alter table olist_customers_dataset add constraint foreign key(customer_zip_code_prefix) references olist_geolocation_dataset(geolocation_zip_code_prefix);

desc olist_customers_dataset;

alter table olist_sellers_dataset add constraint foreign key(seller_zip_code_prefix) references olist_geolocation_dataset(geolocation_zip_code_prefix);


desc olist_sellers_dataset;

alter table olist_order_items_dataset add primary key olist_order_items_dataset(order_item_id);

desc olist__dataset;


use cart_insight;
truncate table olist_customers_dataset;


select * from cart_insight.olist_customers_dataset;

rollback transaction;






   
