## menu_items
| column        | type      | key/rule        |
|---------------|-----------|-----------------|
| item_id       | INT       | PRIMARY KEY     |
| name          | VARCHAR(50) |               |
| price         | DECIMAL(8,2)|               |
| stock         | INT       |                 |
| category      | VARCHAR(30) |               |
| is_available  | BOOLEAN   |                 |


## orders
| column        | type      | key/rule        |
|---------------|-----------|-----------------|
| order_id       | INT       | PRIMARY KEY     |
|ordered_at    | datetime.    |                 |

## order_items
| column        | type      | key/rule        |
|---------------|-----------|-----------------|
|id              |INT       |PRIMARY KEY     |
|order_id        |INT        | FOREIGN KEY.   |
|item_id         |INT        | FOREIGN KEY.   |
|quantity        |INT        |                |





## suppliers
| column        | type      | key/rule        |
|---------------|-----------|-----------------|
| supplier_id       | INT       | PRIMARY KEY     |
| name          | VARCHAR(30)         |              |
|contact        | VARCHAR(20)           |                 |