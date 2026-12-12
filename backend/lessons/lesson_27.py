import pymysql

conn = pymysql.connect(host="localhost",user="root",
                        password="Benadict@07",database="deeps_cafe")

cursor = conn.cursor()

# cursor.execute("SELECT * FROM menu_items")

# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# def find_item(name):
#     cursor.execute("SELECT * FROM menu_items WHERE name = %s",(name,))
#     return cursor.fetchone()


# print(find_item("Pizza"))
# print(find_item("' OR '1'='1")) 

def restock(item_id,amount):
    cursor.execute("UPDATE menu_items SET stock = %s   WHERE item_id = %s", (amount,item_id))
    conn.commit()
    

    print("Success")

    cursor.execute("SELECT * FROM menu_items")

    rows = cursor.fetchall()

    for row in rows:
        print(row)

print(restock(2,10))
cursor.close()
conn.close()