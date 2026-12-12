Action       | HTTP request     |    SQL         |code line in main.py      | 
add item     | POST             | INSERT         |@app.post("/menu")        |
list menu    | GET              | SELECT         |@app.get("/menu")         |
see one item | GET              | SELECT by ID   |@app.get("/menu/{item_id}")|
change item  | PUT/PATCH        | UPDATE SET     |@app.put("/menu/{item_id}")|
remove item  | DELETE           | DELETE         |@app.delete("/menu/{item_id}")|
place order. | POST             | SELECT,UPDATE  |@app.post("/order)           |
