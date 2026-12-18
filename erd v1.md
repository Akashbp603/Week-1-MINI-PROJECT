ERD 1 OF -MOBILE SHOP INVENTORY MANAGEMNET SYSYTEMS

ENTITIES1- BRANDS
ATTRIBUTE           DATA TYPE           KEY
brand_id            Serial              primary key
brand_name          Varchar(50)         unique

ENTITY 2 BRANDS
ATTRIBUTE           DATA TYPE           KEY
mobile_id           serail              primary key
brand_id            INT                 Foreign key
model               varchar(50)
price               INT
qunatity            INT


RELATIONSHIP
One brand can have multiple mobile models.
Relationship -- one-to-many

Foreign Key
mobiles.brand_id references brands.brand_id.

# database
Postgre SQL