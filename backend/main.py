from fastapi import FastAPI, HTTPException
from schemas import Product, Order, ProductPatch, ProductRequest
from models import MenuItem,ItemOutOfStock,InvalidOrder
from db import get_conn
from models_db import MenuItemDB,SessionLocal


app = FastAPI()


@app.get("/")
def welcome():
    return {"restaurant" : "Deeps Cafe" , "status" : "open"}

@app.get("/menu")
def menu_list(available_only: bool = False,max_price: float = None, item_id: int = None ,low_stock : bool = False,category: str = None):
    session = SessionLocal()
    query = session.query(MenuItemDB) 
    if available_only:
        query = query.filter(MenuItemDB.is_available == True)
    if max_price is not None:
        query = query.filter(MenuItemDB.price <= max_price)
    if item_id is not None:
        query = query.filter(MenuItemDB.item_id == item_id)
    if low_stock:
        query = query.filter(MenuItemDB.stock <= 5)
    if category is not None:
        query = query.filter(MenuItemDB.category == category)
    rows = query.all()
    session.close()
    return rows
    

    # conn = get_conn()
    # cursor = conn.cursor()

    # sql = "SELECT * FROM menu_items WHERE TRUE "
    # params = []

    # if available_only:
    #     sql += "AND is_available = TRUE"
    # if max_price is not None:
    #     sql += "AND price <= %s"
    #     params.append(max_price)
    # if item_id is not None:
    #     sql += "AND item_id =%s"
    #     params.append(item_id)
    # if low_stock:
    #     sql += "AND stock <= 5"
    # if category is not None:
    #     sql += "AND category = %s"
    #     params.append(category)

    # cursor.execute(sql, tuple(params))
    # rows = cursor.fetchall()
    # conn.close()
    # return rows

    
@app.post("/menu", status_code = 201)
def add_menu(product : ProductRequest):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO menu_items (name, price, stock, category, is_available) VALUES (%s,%s,%s,%s,%s)",
     (product.name, product.price, product.stock, product.category, product.is_available)) 
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"added": {"item_id": new_id, **product.model_dump()}}
    # for item in menu:
    #     if item.name.lower() == product.name.lower():
    #         raise HTTPException(409, "Product already exists")
    # new_item = MenuItem(MenuItem.next_id, product.name, product.price,
    #                 product.stock, product.category, product.is_available)
    # menu.append(new_item)
    # MenuItem.next_id += 1
    # return {"added": new_item.to_dict()}

@app.put("/menu/{item_id}")
def update_item(item_id : int,product: Product):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE menu_items SET name=%s, price=%s, stock=%s, category=%s, is_available=%s WHERE item_id=%s",
        (product.name, product.price, product.stock, product.category, product.is_available, item_id))
    updated = cursor.rowcount
    conn.commit()
    conn.close()
    if updated == 0:
        raise HTTPException(404, "Item missing")
    return {"message": "Changes applied"}
    # for i,item in enumerate(menu):
    #     if item.item_id == item_id:
    #         data = product.model_dump()
    #         data["item_id"] = item_id
    #         menu[i] = MenuItem.from_dict(data)
    #         return {"message": "Changes applied"}
    # raise HTTPException(404, "Item missing")    

@app.patch("/menu/{item_id}")
def patch_item(item_id : int,product: ProductPatch):
    patch_data = product.model_dump(exclude_unset = True)
    if not patch_data:
        return {"message": "Nothing to update"}
    set_clause = ", ".join(f"{key} = %s" for key in patch_data)
    params = list(patch_data.values()) + [item_id]
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(f"UPDATE menu_items SET {set_clause} WHERE item_id = %s", tuple(params))
    row_changed = cursor.rowcount
    conn.commit()
    conn.close()
    if row_changed == 0:
        raise HTTPException(404, "Item missing")
    return {"message": "Changes applied"}
    # for item in menu:
    #     if item.item_id == item_id:
    #         patch_data = product.model_dump(exclude_unset = True)
    #         for key, value in patch_data.items():
    #             setattr(item, key, value)
    #         return {"message": "Changes applied"}
    # raise HTTPException(404, "Item missing") 
                



@app.delete("/menu/{item_id}")
def delete_item(item_id: int):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM menu_items WHERE item_id = %s", (item_id,))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    if deleted == 0:
        raise HTTPException(404, "Item missing")
    return {"deleted": item_id}
    # for item in menu:
    #     if item.item_id == item_id:
    #         menu.remove(item)
    #         return {"deleted": item.name}
    # raise HTTPException(404, "Item missing")


@app.post("/order",status_code=201)
def order_item(order : Order):
    conn = get_conn()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM menu_items WHERE name =%s",(order.product_name,))
        item = cursor.fetchone()
        if item is None:
            raise InvalidOrder(f"{order.product_name} not on menu")
        if item["stock"] < order.quantity:
            raise ItemOutOfStock(f"only {item['stock']} left")
        cursor.execute("UPDATE menu_items SET stock = stock - %s WHERE item_id = %s",(order.quantity, item["item_id"]))
        conn.commit()
        conn.close()
        return {"ordered": order.product_name, "quantity": order.quantity,"stock_left": item["stock"] - order.quantity } 
    except InvalidOrder as e:
        conn.rollback(); conn.close()
        raise HTTPException(422, str(e))
    except ItemOutOfStock as e:
        conn.rollback(); conn.close()
        raise HTTPException(409, str(e))
    # try:
    #     for item in menu:
    #         if item.name.lower() == order.product_name.lower():
    #             item.sell(order.quantity)
    #             return {"order":order.product_name,"quantity":order.quantity,"stock_left":item.stock}
    #     raise InvalidOrder(f"{order.product_name} not on menu")
    # except InvalidOrder as e:
    #     raise HTTPException(422, str(e))
    # except ItemOutOfStock as e:
    #     raise HTTPException(409, str(e))


@app.get("/menu/{item_id}")
def menu_item(item_id: int):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM menu_items WHERE item_id = %s", (item_id,))
    item = cursor.fetchone()
    conn.close()
    if item is None:
        raise HTTPException(404,"Product not found")
    return item

@app.get("/about")
def about():
    return {"description":"This app will work as manger to your restaurent system", "version": 1}