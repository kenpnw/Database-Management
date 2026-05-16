import os
import sqlite3
from typing import List, Dict, Any, Optional

class DatabaseManager:
    def __init__(self, db_name: str = "supermarket_data.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._initialize_schema()

    def _initialize_schema(self):
        # Load schema from file or inline SQL
        current_dir = os.path.dirname(os.path.abspath(__file__))
        sql_file_path = os.path.join(current_dir, "supermarket_data.sql")
        with open(sql_file_path, "r") as f:
            self.conn.executescript(f.read())
        self.conn.commit()

    # Generic Helpers
    def _execute(self, query: str, params: tuple = (), fetch: bool = False):
        self.cursor.execute(query, params)
        self.conn.commit()
        if fetch:
            rows = self.cursor.fetchall()
            return [dict(row) for row in rows]
        return self.cursor.lastrowid

    # Product
    def insert_product(self, product: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO product (product_id, product_name, unit, purchase_price, retail_price, current_stock)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (product["product_id"], product["product_name"], product.get("unit","bag"),
              product.get("purchase_price"), product.get("retail_price"), product.get("current_stock",0)))
    
    def select_products(self) -> List[Dict[str, Any]]:
        return self._execute("SELECT * FROM product", fetch=True)
    
    def update_product_stock(self, product_id: int, new_stock: float, employee_id: int) -> int:
        # employee_id is just logged/validated externally if needed
        return self._execute("UPDATE product SET current_stock = ? WHERE product_id = ?",
                             (new_stock, product_id))

    def delete_product(self, product_id: int) -> int:
        return self._execute("DELETE FROM product WHERE product_id = ?", (product_id,))

    # Supplier
    def insert_supplier(self, supplier: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO supplier (supplier_id, supplier_name, contact_name, phone, email, address)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (supplier["supplier_id"], supplier["supplier_name"], supplier.get("contact_name"),
              supplier.get("phone"), supplier.get("email"), supplier.get("address")))

    def select_suppliers(self) -> List[Dict[str, Any]]:
        return self._execute("SELECT * FROM supplier", fetch=True)
    
    # TODO
    def update_supplier(self, supplier_id: int, fields: dict) -> int:
        return

    def delete_supplier(self, supplier_id: int) -> int:
        return self._execute("DELETE FROM supplier WHERE supplier_id = ?", (supplier_id,))
    
    # Employee
    def insert_employee(self, emp: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO employee (employee_id, emp_no, full_name, phone, email, role, is_active, hired_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (emp["employee_id"], emp["emp_no"], emp["full_name"], emp.get("phone"),
              emp.get("email"), emp.get("role","staff"), emp.get("is_active",1), emp.get("hired_at")))

    def select_employee(self, emp_id: Optional[int]=None, emp_no: Optional[str]=None) -> Optional[Dict[str, Any]]:
        if emp_id:
            rows = self._execute("SELECT * FROM employee WHERE employee_id = ?", (emp_id,), fetch=True)
        else:
            rows = self._execute("SELECT * FROM employee WHERE emp_no = ?", (emp_no,), fetch=True)
        return rows[0] if rows else None
    
    # TODO
    def update_employee(self, employee_id: int, fields: dict) -> int:
        return
    
    def delete_employee(self, employee_id: int) -> int:
        return self._execute("DELETE FROM employee WHERE employee_id = ?", (employee_id,))

    # Customer
    def insert_customer(self, cust: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO customer (customer_id, customer_name, phone, email)
            VALUES (?, ?, ?, ?)
        """, (cust["customer_id"], cust["customer_name"], cust.get("phone"), cust.get("email")))

    def select_customers(self) -> List[Dict[str, Any]]:
        return self._execute("SELECT * FROM customer", fetch=True)

    # TODO
    def update_customer(self, customer_id: int, fields: dict) -> int:
        return

    def delete_customer(self, customer_id: int) -> int:
        return self._execute("DELETE FROM customer WHERE customer_id = ?", (customer_id,))
    
    # Purchase Order
    def insert_purchase_order(self, po: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO purchase_order (po_id, supplier_id, employee_id, note, created_time)
            VALUES (?, ?, ?, ?, ?)
        """, (po["po_id"], po["supplier_id"], po["employee_id"], po.get("note"), po["created_time"]))

    def insert_purchase_order_item(self, item: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO purchase_order_item (poi_id, po_id, product_id, qty, unit_price, note)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (item["poi_id"], item["po_id"], item["product_id"], item["qty"], item["unit_price"], item.get("note")))

    # Sales Order
    def insert_sales_order(self, so: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO sales_order (so_id, customer_id, employee_id, note, created_time)
            VALUES (?, ?, ?, ?, ?)
        """, (so["so_id"], so.get("customer_id"), so["employee_id"], so.get("note"), so["created_time"]))

    def insert_sales_order_item(self, item: Dict[str, Any]) -> int:
        return self._execute("""
            INSERT INTO sales_order_item (soi_id, so_id, product_id, qty, unit_price, note, created_time)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (item["soi_id"], item["so_id"], item["product_id"], item["qty"], item["unit_price"],
              item.get("note"), item["created_time"]))

    def close(self):
        self.conn.close()
