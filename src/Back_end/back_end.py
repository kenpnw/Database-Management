from flask import Flask, request, jsonify
from db_manager import DatabaseManager
from flask_cors import CORS


app = Flask(__name__)
CORS(app)
db = DatabaseManager()

# Products
@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(db.select_products())

@app.route("/products", methods=["POST"])
def add_product():
    data = request.json
    db.insert_product(data)
    return jsonify({"status": "inserted"}), 201

@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.json
    new_stock = data.get("current_stock")
    employee_id = data.get("employee_id") or data.get("emp_no")
    db.update_product_stock(product_id, new_stock, employee_id)
    return jsonify({"status": "updated"}), 200

@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    db.delete_product(product_id)
    return jsonify({"status": "deleted"}), 200

# Suppliers
@app.route("/suppliers", methods=["GET"])
def get_suppliers():
    return jsonify(db.select_suppliers())

@app.route("/suppliers", methods=["POST"])
def add_supplier():
    data = request.json
    db.insert_supplier(data)
    return jsonify({"status": "inserted"}), 201

# @app.route("/suppliers/<int:supplier_id>", methods=["PUT"])
# def update_supplier(supplier_id):
#     data = request.json or {}
#     changed = db.update_supplier(supplier_id, data)
#     if changed == 0:
#         return jsonify({"error": "Supplier not found or no changes"}), 404
#     return jsonify({"status": "updated"}), 200

@app.route("/suppliers/<int:supplier_id>", methods=["DELETE"])
def delete_supplier(supplier_id):
    deleted = db.delete_supplier(supplier_id)
    if deleted == 0:
        return jsonify({"error": "Supplier not found"}), 404
    return jsonify({"status": "deleted"}), 200

# Employees
@app.route("/employees/<int:emp_id>", methods=["GET"])
def get_employee(emp_id):
    emp = db.select_employee(emp_id)
    return jsonify(emp) if emp else (jsonify({"error":"not found"}),404)

@app.route("/employees/by_no/<string:emp_no>", methods=["GET"])
def get_employee_by_no(emp_no):
    emp = db.select_employee(emp_no=emp_no)
    return jsonify(emp) if emp else (jsonify({"error":"not found"}),404)

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.json
    db.insert_employee(data)
    return jsonify({"status":"inserted"}),201

# @app.route("/employees/<int:employee_id>", methods=["PUT"])
# def update_employee(employee_id):
#     data = request.json or {}
#     changed = db.update_employee(employee_id, data)
#     if changed == 0:
#         return jsonify({"error": "Employee not found or no changes"}), 404
#     return jsonify({"status": "updated"}), 200

@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    deleted = db.delete_employee(employee_id)
    if deleted == 0:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify({"status": "deleted"}), 200

# Customers
@app.route("/customers", methods=["GET"])
def get_customers():
    return jsonify(db.select_customers())

@app.route("/customers", methods=["POST"])
def add_customer():
    data = request.json
    db.insert_customer(data)
    return jsonify({"status":"inserted"}),201

# @app.route("/customers/<int:customer_id>", methods=["PUT"])
# def update_customer(customer_id):
#     data = request.json or {}
#     changed = db.update_customer(customer_id, data)
#     if changed == 0:
#         return jsonify({"error": "Customer not found or no changes"}), 404
#     return jsonify({"status": "updated"}), 200

@app.route("/customers/<int:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    deleted = db.delete_customer(customer_id)
    if deleted == 0:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify({"status": "deleted"}), 200

# Purchase Orders
@app.route("/purchase_orders", methods=["POST"])
def add_po():
    data = request.json
    db.insert_purchase_order(data)
    return jsonify({"status":"inserted"}),201

@app.route("/purchase_order_items", methods=["POST"])
def add_po_item():
    data = request.json
    db.insert_purchase_order_item(data)
    return jsonify({"status":"inserted"}),201

# Sales Orders
@app.route("/sales_orders", methods=["POST"])
def add_so():
    data = request.json
    db.insert_sales_order(data)
    return jsonify({"status":"inserted"}),201

@app.route("/sales_order_items", methods=["POST"])
def add_so_item():
    data = request.json
    db.insert_sales_order_item(data)
    return jsonify({"status":"inserted"}),201

if __name__ == "__main__":
    # Set debug as False to stop reload
    app.run(debug=True)


# 用cmd测试数据库
# 为了方便，先将插入数据的部分注释掉来测试数据
# 保证你有curl
# 添加货物
# curl -X POST http://localhost:5000/products -H "Content-Type: application/json" -d "{\"product_id\":1,\"product_name\":\"Cement\",\"unit\":\"bag\",\"purchase_price\":50.0,\"retail_price\":70.0,\"current_stock\":100}"
# 展示货物
# curl http://localhost:5000/products
# 更新货物信息
# curl -X PUT http://localhost:5000/products/1 -H "Content-Type: application/json" -d "{\"current_stock\":120,\"employee_id\":101}"
# 再次展示
# curl http://localhost:5000/products
# 删除刚刚创建的货物
# curl -X DELETE http://localhost:5000/products/1

# cmd检测货物量
# $response = curl http://localhost:5000/products
# $products = $response.Content | ConvertFrom-Json
# $products.Count # 输出50则说明返回了全部产品
