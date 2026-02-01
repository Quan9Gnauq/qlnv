
import tkinter as tk
from tkinter import ttk,messagebox
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",        
    user="root",             
    passwd="",             
    database="quanlynhanvien"        
)

def themnv():
    t, n, e = TD.get(), ND.get(), Email.get()
    try:
        cur = conn.cursor()
        sql = "INSERT INTO binhluan (tieudebl, noidungbl, emailkh) VALUES (%s,%s,%s)"
        cur.execute(sql, (t, n, e))
        conn.commit()
        messagebox.showinfo("Thông báo", "Thêm thành công!")
        showds()
    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))
        
def showds():
    for i in view.get_children():
        view.delete(i)
    cur = conn.cursor()
    cur.execute("SELECT * FROM binhluan")
    rows = cur.fetchall()
    for row in rows:
        view.insert("", tk.END, values=row)
        
def xoanv():
    selected = view.selection()
    if not selected:
        messagebox.showwarning("Cảnh báo", "Chọn 1 dòng để xóa")
        return
    item = view.item(selected[0])
    nv_id = item['values'][0]
    cur = conn.cursor()
    cur.execute("DELETE FROM binhluan WHERE mabl=%s", (nv_id,))
    conn.commit()
    showds()

def update():
    selected = view.selection()
    if not selected:
        messagebox.showwarning("Cảnh báo", "Chọn 1 dòng để sửa")
        return
    item = view.item(selected[0])
    nv_id = item['values'][0]

    td = TD.get()
    nd = ND.get()
    email = Email.get()

    cur = conn.cursor()
    sql = """
        UPDATE binhluan 
        SET tieudebl=%s, noidungbl=%s, emailkh=%s
        WHERE mabl=%s
    """
    values = (td, nd, email, nv_id)
    try:
        cur.execute(sql, values)
        conn.commit()
        showds()  
        messagebox.showinfo("Thông báo", "Đã cập nhật bình luận")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        
root = tk.Tk()
root.title("Quản lý Bình luận")
root.geometry("800x500")

TD = tk.StringVar()
ND = tk.StringVar()
Email = tk.StringVar()

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Tiêu đề").grid(row=3, column=0)
tk.Entry(form_frame, textvariable=TD).grid(row=3, column=1)

tk.Label(form_frame, text="Nội dung").grid(row=4, column=0)
tk.Entry(form_frame, textvariable=ND).grid(row=4, column=1)

tk.Label(form_frame, text="Email").grid(row=5, column=0)
tk.Entry(form_frame, textvariable=Email).grid(row=5, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Thêm", command=themnv).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Xóa", command=xoanv).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Sửa", command=update).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Làm mới", command=showds).grid(row=0, column=3, padx=5)

view = ttk.Treeview(root, columns=("Tiêu đề","Nội dung","Email"), show="headings")
view.pack(fill=tk.BOTH, expand=True)

for col in view["columns"]:
    view.heading(col, text=col)
showds()

root.mainloop()
conn.close()