import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import hashlib

DB_CONFIG = {
    "host": "localhost",
    "user": "root",        
    "password": "",        
    "database": "quanlynhanvien"
}

def connect_db():
    return mysql.connector.connect(**DB_CONFIG)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user():
    username = entry_username.get()
    password = entry_password.get()
    fullname = entry_fullname.get()
    ngaysinh = entry_ngaysinh.get()
    email = entry_email.get()
    dienthoai = entry_dienthoai.get()

    if not username or not password or not email:
        messagebox.showwarning("Lỗi", "Vui lòng nhập đầy đủ thông tin")
        return
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO nhanvien (username, password, fullname, ngaysinh, email, dienthoai) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (username, password, fullname, ngaysinh, email, dienthoai)
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Thành công", "Đăng ký thành công!")
        entry_username.delete(0, tk.END)
        entry_password.delete(0, tk.END)
        entry_fullname.delete(0, tk.END)
        entry_ngaysinh.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_dienthoai.delete(0, tk.END)
    except mysql.connector.Error as e:
        messagebox.showerror("Lỗi Mysql",str(e))

def login_user():
    username = entry_login_username.get()
    password = entry_login_password.get()

    if not username or not password:
        messagebox.showwarning("Lỗi", "Vui lòng nhập đầy đủ thông tin!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM nhanvien WHERE username=%s AND password=%s",
            (username, password)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            messagebox.showinfo("Thành công", f"Xin chào {username}!")
            open_home(username)
        else:
            messagebox.showerror("Lỗi", "Sai tên đăng nhập hoặc mật khẩu!")
    except mysql.connector.Error as e:
        messagebox.showerror("Lỗi MySQL", str(e))

def insert_product(pid, name):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO loaisp (maloai, tenloai) VALUES (%s, %s)", (pid, name))
    conn.commit()
    conn.close()

def update_product(pid, name):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE loaisp SET tenloai=%s WHERE maloai=%s", (name, pid))
    conn.commit()
    conn.close()

def delete_product(pid):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM loaisp WHERE maloai=%s", (pid,))
    conn.commit()
    conn.close()

def search_products(keyword=""):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT maloai, tenloai FROM loaisp WHERE tenloai LIKE %s", ('%' + keyword + '%',))
    rows = cursor.fetchall()
    conn.close()
    return rows

def open_home(username):
    home_win = tk.Toplevel(root)
    home_win.title("Trang chủ - Quản lý Loại sản phẩm")
    home_win.geometry("550x400")
    tk.Label(home_win, text=f"Xin chào {username}!", font=("Arial", 14)).pack(pady=10)
    
    frame_search = tk.Frame(home_win)
    frame_search.pack(pady=5, fill="x")
    tk.Label(frame_search, text="Tìm kiếm:").pack(side="left", padx=5)
    entry_search = tk.Entry(frame_search)
    entry_search.pack(side="left", fill="x", expand=True, padx=5)
    tk.Button(frame_search, text="Tìm", command=lambda: load_data(tree, entry_search.get())).pack(side="left", padx=5)
    tk.Button(frame_search, text="Làm mới", command=lambda: load_data(tree)).pack(side="left")

    tree = ttk.Treeview(home_win, columns=("maloai", "tenloai"), show="headings")
    tree.heading("maloai", text="ID")
    tree.heading("tenloai", text="Loại sản phẩm")
    tree.column("maloai", width=100, anchor="center")
    tree.column("tenloai", width=300)
    tree.pack(fill="both", expand=True, pady=10)

    frame_btn = tk.Frame(home_win)
    frame_btn.pack(pady=10)

    tk.Button(frame_btn, text="Thêm", width=10, command=lambda: open_add_window(tree)).grid(row=0, column=0, padx=5)
    tk.Button(frame_btn, text="Sửa", width=10, command=lambda: open_edit_window(tree)).grid(row=0, column=1, padx=5)
    tk.Button(frame_btn, text="Xóa", width=10, command=lambda: delete_item(tree)).grid(row=0, column=2, padx=5)
    tk.Button(frame_btn, text="Đăng xuất", width=10, command=home_win.destroy).grid(row=0, column=3, padx=5)
    load_data(tree)

def load_data(tree, keyword=""):
    for i in tree.get_children():
        tree.delete(i)
    rows = search_products(keyword)
    for r in rows:
        tree.insert("", "end", values=r)
        
def open_add_window(tree):
    add_win = tk.Toplevel(root)
    add_win.title("Thêm sản phẩm")
    add_win.geometry("300x200")

    tk.Label(add_win, text="ID:").pack(pady=5)
    entry_id = tk.Entry(add_win)
    entry_id.pack(pady=5)

    tk.Label(add_win, text="Tên sản phẩm:").pack(pady=5)
    entry_name = tk.Entry(add_win)
    entry_name.pack(pady=5)

    def save_data():
        pid = entry_id.get()
        pname = entry_name.get()
        if not pid.isdigit() or not pname:
            messagebox.showwarning("Lỗi", "ID phải là số và tên không được để trống!")
            return
        try:
            insert_product(int(pid), pname)
            load_data(tree)
            add_win.destroy()
        except mysql.connector.Error as e:
            messagebox.showerror("Lỗi MySQL", str(e))

    tk.Button(add_win, text="Lưu", command=save_data).pack(pady=10)


def open_edit_window(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Thông báo", "Chọn sản phẩm để sửa!")
        return
    item = selected[0]
    values = tree.item(item, "values")
    pid, pname = values

    edit_win = tk.Toplevel(root)
    edit_win.title("Sửa sản phẩm")
    edit_win.geometry("300x200")

    tk.Label(edit_win, text="ID (không sửa):").pack(pady=5)
    entry_id = tk.Entry(edit_win)
    entry_id.insert(0, pid)
    entry_id.config(state="disabled")
    entry_id.pack(pady=5)

    tk.Label(edit_win, text="Tên sản phẩm:").pack(pady=5)
    entry_name = tk.Entry(edit_win)
    entry_name.insert(0, pname)
    entry_name.pack(pady=5)
    
    def update_data():
        new_name = entry_name.get()
        if not new_name:
            messagebox.showwarning("Lỗi", "Tên không được để trống!")
            return

        try:
            update_product(pid, new_name)
            load_data(tree)
            edit_win.destroy()
        except mysql.connector.Error as e:
            messagebox.showerror("Lỗi MySQL", str(e))
    tk.Button(edit_win, text="Cập nhật", command=update_data).pack(pady=10)

def delete_item(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Thông báo", "Chọn sản phẩm để xóa!")
        return
    item = selected[0]
    pid = tree.item(item, "values")[0]

    confirm = messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa sản phẩm ID {pid}?")
    if confirm:
        try:
            delete_product(pid)
            load_data(tree)
        except mysql.connector.Error as e:
            messagebox.showerror("Lỗi MySQL", str(e))


root = tk.Tk()
root.title("Login & Register App")
root.geometry("400x300")

tab_control = ttk.Notebook(root)

login_tab = tk.Frame(tab_control)
tab_control.add(login_tab, text="Đăng nhập")

tk.Label(login_tab, text="Tên đăng nhập:").pack(pady=5)
entry_login_username = tk.Entry(login_tab)
entry_login_username.pack()

tk.Label(login_tab, text="Mật khẩu:").pack(pady=5)
entry_login_password = tk.Entry(login_tab, show="*", width=30)
entry_login_password.pack()

tk.Button(login_tab, text="Đăng nhập", command=login_user).pack(pady=15)

register_tab = tk.Frame(tab_control)
tab_control.add(register_tab, text="Đăng ký")

tk.Label(register_tab, text="Tên đăng nhập:").pack(pady=5)
entry_username = tk.Entry(register_tab, width=30)
entry_username.pack()

tk.Label(register_tab, text="Mật khẩu:").pack(pady=5)
entry_password = tk.Entry(register_tab, show="*", width=30)
entry_password.pack()

tk.Label(register_tab, text="Fullname:").pack(pady=5)
entry_fullname = tk.Entry(register_tab, width=30)
entry_fullname.pack()

tk.Label(register_tab, text="Ngày sinh:").pack(pady=5)
entry_ngaysinh = tk.Entry(register_tab, width=30)
entry_ngaysinh.pack()

tk.Label(register_tab, text="Email:").pack(pady=5)
entry_email = tk.Entry(register_tab, width=30)
entry_email.pack()

tk.Label(register_tab, text="Điện thoại:").pack(pady=5)
entry_dienthoai = tk.Entry(register_tab, width=30)
entry_dienthoai.pack()

tk.Button(register_tab, text="Đăng ký", command=register_user).pack(pady=15)

tab_control.pack(expand=1, fill="both")

root.mainloop()