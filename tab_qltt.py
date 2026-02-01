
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
    t, n, a, g, n = Tieude.get(), Noidung.get(), Anh.get(), TG.get(), NV.get()
    try:
        cur = conn.cursor()
        sql = "INSERT INTO tintuc (tieude, noidung, anh, tacgia, ngayviet) VALUES (%s,%s,%s,%s,%s)"
        cur.execute(sql, (t, n, a, g, n))
        conn.commit()
        messagebox.showinfo("Thông báo", "Thêm thành công!")
        showds()
    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))
        
def showds():
    for i in view.get_children():
        view.delete(i)
    cur = conn.cursor()
    cur.execute("SELECT * FROM tintuc")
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
    cur.execute("DELETE FROM tintuc WHERE matt=%s", (nv_id,))
    conn.commit()
    showds()

def update():
    selected = view.selection()
    if not selected:
        messagebox.showwarning("Cảnh báo", "Chọn 1 dòng để sửa")
        return
    item = view.item(selected[0])
    nv_id = item['values'][0]

    td = Tieude.get()
    nd = Noidung.get()
    an = Anh.get()
    tg = TG.get()
    nv = NV.get()

    cur = conn.cursor()
    sql = """
        UPDATE tintuc
        SET tieude=%s, noidung=%s, anh=%s, tacgia=%s, ngayviet=%s
        WHERE matt=%s
    """
    values = (td, nd, an, tg, nv, nv_id)
    try:
        cur.execute(sql, values)
        conn.commit()
        showds()  
        messagebox.showinfo("Thông báo", "Đã cập nhật tin tức")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        
root = tk.Tk()
root.title("Quản lý tin tức")
root.geometry("800x500")

Tieude = tk.StringVar()
Noidung = tk.StringVar()
Anh = tk.StringVar() 
TG = tk.StringVar()
NV = tk.StringVar()

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Tiêu đề").grid(row=2, column=0)
tk.Entry(form_frame, textvariable=Tieude).grid(row=2, column=1)

tk.Label(form_frame, text="Nội dung").grid(row=3, column=0)
tk.Entry(form_frame, textvariable=Noidung).grid(row=3, column=1)

tk.Label(form_frame, text="Ảnh").grid(row=4, column=0)
tk.Entry(form_frame, textvariable=Anh).grid(row=4, column=1)

tk.Label(form_frame, text="Tác giả").grid(row=5, column=0)
tk.Entry(form_frame, textvariable=TG).grid(row=5, column=1)

tk.Label(form_frame, text="Ngày viết").grid(row=6, column=0)
tk.Entry(form_frame, textvariable=NV).grid(row=6, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Thêm", command=themnv).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Xóa", command=xoanv).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Sửa", command=update).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Làm mới", command=showds).grid(row=0, column=3, padx=5)

view = ttk.Treeview(root, columns=("MATT","Tiêu đề", "Nội dung", "Ảnh", "Tác giả", "Ngày viết"), show="headings")
view.pack(fill=tk.BOTH, expand=True)

for col in view["columns"]:
    view.heading(col, text=col)
showds()

root.mainloop()
conn.close()