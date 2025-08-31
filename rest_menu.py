import sqlite3
from datetime import datetime
conn=sqlite3.connect('menu.db')
cursor=conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS food_items (number INTEGER PRIMARY KEY AUTOINCREMENT ,
               item TEXT,
               price REAL,
               category TEXT)
              ''' )  

cursor.execute('''CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY AUTOINCREMENT ,
               table_number NUMERIC NOT NULL,time_of_order TEXT NOT NULL,
               status TEXT NOT NULL DEFAULT 'pending....')'''); 

cursor.execute('''CREATE TABLE IF NOT EXISTS bill(id INTEGER PRIMARY KEY AUTOINCREMENT,
               order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
               menu_id INTEGER NOT NULL REFERENCES food_items(number),
               quantity INTEGER NOT NULL,
               price REAL NOT NULL)'''); 
def add_item(name,price,category):
    cursor.execute('''INSERT INTO food_items(item,price,category) VALUES(?,?,?)''',(name,price,category))
    conn.commit()
    print("inserted successfully: ")
def view_order():
    cursor.execute('''SELECT* FROM food_items''')
    rows=cursor.fetchall()
    for row in rows:
        print(row)
def delete_order(name):
    cursor.execute('''DELETE FROM food_items WHERE item=?''',(name,))
    conn.commit()
    print("item deleted")
def update_item(new_name,new_price,old_name):
    cursor.execute('''UPDATE food_items SET item=?,price=? WHERE item=? ''',(new_name,new_price,old_name))
    conn.commit()
    print("menu updated")

#***********************************ORDER TABLE*************************************************

def order(table_no,items):
    cursor.execute('INSERT INTO orders(table_number,time_of_order) VALUES(?,?)',(table_no,datetime.now()))
    order_id=cursor.lastrowid

    for menu_id,qty in items:
        price=cursor.execute('SELECT price FROM food_items WHERE number=?',(menu_id,)).fetchone()[0]
        cursor.execute('INSERT INTO bill(order_id,menu_id,quantity,price) VALUES(?,?,?,?)', (order_id, menu_id, qty, price))
        
    conn.commit()
    print(f"{order_id} id created for {table_no}")
    return order_id

def order_status(order_id,status):
    conn.execute('UPDATE orders SET status=? WHERE id=? ',(status,order_id))
    conn.commit()
    print(f"order status of {order_id} updated to {status}")

def show(order_id):
    items = conn.execute('''
        SELECT food_items.item, bill.quantity, bill.price,
               (bill.quantity * bill.price) AS subtotal
        FROM bill
        JOIN food_items ON bill.menu_id = food_items.number
        WHERE bill.order_id = ?
    ''', (order_id,)).fetchall()

    total = 0
    for name, qty, price, subtotal in items:
        print(f"- {name} x{qty} @ ${price:.2f} = ${subtotal:.2f}")
        total += subtotal

    print(f"TOTAL = ${total:.2f}\n")


    
def main():
    while True:
        print("""
====== Restaurant Menu System ======
1. View Menu
2. Add Item
3. Update Price
4. Delete Item
5. Create Order
6. Show Order
7. Update Order Status
0. Exit
""")
        choice=int(input("choice from 1-6 and for exit 0  "))
        if choice==1:
            view_order()
        elif choice==2:
            name=input("name of item you want to add: ")
            price=float(input("price of item added: "))
            cat=input("enter category of item: ")
            add_item(name,price,cat)
        elif choice==3:
            new_name=input("name of item you want to add: ")
            new_price=float(input("price of item added"))
            old_name=input("enter name of old food item")
            update_item(name,price,old_name)
        elif choice==4:
            name=input("enter name of item you want to delete: ")
            delete_order(name)
        elif choice==5:
            table=int(input("table number: "))
            items=[]
            while True:
                menu_id=int(input("enter menu id: "))
                qty = int(input("quantity  "))
                items.append((int(menu_id), qty))
                order_id = order(table, items)
                show(order_id)
                cont=int(input("enter 1 if you wish to continue  "))
                if cont==1:
                    continue
                else:
                    print("thank you for using.....")
                    break
        elif choice==6:
            id = int(input("Order ID: "))
            show(id)
        elif choice==7:
            id = int(input("Order ID: "))
            status = input("New Status (Pending/Served/Paid): ")
            order_status(id, status)
        elif choice==0:
            print("exiting.... ")
            break
        else:
            print("Invalid choice ")
    conn.close()
main()



            


