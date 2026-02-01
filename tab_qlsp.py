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

def insert_product(pid, t,m,n,s,d):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO sanpham (masp, tensp, maloai, ngaynhap, soluong, dongia) VALUES (%s, %s, %s, %s, %s, %s)", (pid, t, m, n, s, d))
    conn.commit()
    conn.close()

def update_product(pid, t,m,n,s,d):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE sanpham SET tensp=%s, maloai=%s, ngaynhap=%s, soluong=%s, dongia=%s WHERE masp=%s", (t,m,n,s,d,pid))
    conn.commit()
    conn.close()

def delete_product(pid):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sanpham WHERE masp=%s", (pid,))
    conn.commit()
    conn.close()

def search_products(keyword=""):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT masp, tensp, maloai, ngaynhap, soluong, dongia FROM sanpham WHERE tensp LIKE %s", ('%' + keyword + '%',))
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

    tree = ttk.Treeview(home_win, columns=("masp", "tensp", "maloai", "ngaynhap", "soluong", "dongia"), show="headings")
    tree.heading("masp", text="MASP")
    tree.heading("tensp", text="Tên sản phẩm")
    tree.heading("maloai", text="ID")
    tree.heading("ngaynhap", text="Ngày nhập")
    tree.heading("soluong", text="Số lượng")
    tree.heading("dongia", text="Đơn giá")
    
    tree.column("masp", width=50, anchor="center")
    tree.column("tensp", width=150)
    tree.column("maloai", width=150)
    tree.column("ngaynhap", width=150)
    tree.column("soluong", width=150)
    tree.column("dongia", width=150)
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

    tk.Label(add_win, text="MASP:").pack(pady=5)
    entry_masp = tk.Entry(add_win)
    entry_masp.pack(pady=5)

    tk.Label(add_win, text="Tên sản phẩm:").pack(pady=5)
    entry_tensp = tk.Entry(add_win)
    entry_tensp.pack(pady=5)
    
    tk.Label(add_win, text="ID:").pack(pady=5)
    entry_maloai = tk.Entry(add_win)
    entry_maloai.pack(pady=5)
    
    tk.Label(add_win, text="Ngày nhập:").pack(pady=5)
    entry_nn = tk.Entry(add_win)
    entry_nn.pack(pady=5)
    
    tk.Label(add_win, text="Số lượng:").pack(pady=5)
    entry_sl = tk.Entry(add_win)
    entry_sl.pack(pady=5)
    
    tk.Label(add_win, text="Đơn giá:").pack(pady=5)
    entry_dg = tk.Entry(add_win)
    entry_dg.pack(pady=5)

    def save_data():
        pid = entry_masp.get()
        t = entry_tensp.get()
        m = entry_maloai.get()
        n = entry_nn.get()
        s = entry_sl.get()
        d = entry_dg.get()
        if not pid.isdigit() or not t:
            messagebox.showwarning("Lỗi", "ID phải là số và tên không được để trống!")
            return
        if not s.isdigit() or not d.isdigit():
            messagebox.showwarning("Lỗi", "Số lượng và đơn giá phải là số!")
            return
        try:
            insert_product(int(pid), t,m,n,s,d)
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
    pid,t,m,n,s,d = values

    edit_win = tk.Toplevel(root)
    edit_win.title("Sửa sản phẩm")
    edit_win.geometry("300x200")

    tk.Label(edit_win, text="MASP (không sửa):").pack(pady=5)
    entry_masp = tk.Entry(edit_win)
    entry_masp.insert(0, pid)
    entry_masp.config(state="disabled")
    entry_masp.pack(pady=5)

    tk.Label(edit_win, text="Tên sản phẩm:").pack(pady=5)
    entry_tensp = tk.Entry(edit_win)
    entry_tensp.insert(0, t)
    entry_tensp.pack(pady=5)
    
    tk.Label(edit_win, text="ID (không sửa):").pack(pady=5)
    entry_id = tk.Entry(edit_win)
    entry_id.insert(0, m)
    entry_id.config(state="disabled")
    entry_id.pack(pady=5)
    
    tk.Label(edit_win, text="Ngày nhập:").pack(pady=5)
    entry_nn = tk.Entry(edit_win)
    entry_nn.insert(0, n)
    entry_nn.pack(pady=5)
    
    tk.Label(edit_win, text="Số lượng:").pack(pady=5)
    entry_sl = tk.Entry(edit_win)
    entry_sl.insert(0, s)
    entry_sl.pack(pady=5)
    
    tk.Label(edit_win, text="Tên sản phẩm:").pack(pady=5)
    entry_dg = tk.Entry(edit_win)
    entry_dg.insert(0, d)
    entry_dg.pack(pady=5)
    
    def update_data():
        new_tensp = entry_tensp.get()
        new_nn = entry_nn.get()
        new_sl = entry_sl.get()
        new_dg = entry_dg.get()
        if not new_tensp:
            messagebox.showwarning("Lỗi", "Tên không được để trống!")
            return

        try:
            update_product(pid, new_tensp, m, new_nn, new_sl, new_dg)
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