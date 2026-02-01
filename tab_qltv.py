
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
    f, u, p, g, b, e, s =  Fullname.get(), Username.get(), Passwo.get(), gioit.get(), Birthday.get(), Email.get(), SDT.get()
    try:
        cur = conn.cursor()
        sql = "INSERT INTO thanhvien (hoten, user, pass, ngay, gioitinh, emailtv, sdttv) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        cur.execute(sql, (f, u, p, g, b, e, s))
        conn.commit()
        messagebox.showinfo("Thông báo", "Thêm thành công!")
        showds()
    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))
        
def showds():
    for i in view.get_children():
        view.delete(i)
    cur = conn.cursor()
    cur.execute("SELECT * FROM thanhvien")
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
    cur.execute("DELETE FROM thanhvien WHERE matv=%s", (nv_id,))
    conn.commit()
    showds()

def update():
    selected = view.selection()
    if not selected:
        messagebox.showwarning("Cảnh báo", "Chọn 1 dòng để sửa")
        return
    item = view.item(selected[0])
    nv_id = item['values'][0]

    username = Username.get()
    password = Passwo.get()
    fullname = Fullname.get()
    gioi = gioit.get()
    birthday = Birthday.get()
    email = Email.get()
    sdt = SDT.get()

    cur = conn.cursor()
    sql = """
        UPDATE thanhvien 
        SET hoten=%s, user=%s, pass=%s, gioitinh=%s, ngay=%s, emailtv=%s, sdttv=%s
        WHERE matv=%s
    """
    values = (fullname, username, password, gioi, birthday, email, sdt, nv_id)
    try:
        cur.execute(sql, values)
        conn.commit()
        showds()  
        messagebox.showinfo("Thông báo", "Đã cập nhật nhân viên")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))
        
root = tk.Tk()
root.title("Quản lý Thành viên")
root.geometry("800x500")

Username = tk.StringVar()
Passwo = tk.StringVar()
Fullname = tk.StringVar()
gioit = tk.StringVar()
Birthday = tk.StringVar()
Email = tk.StringVar()
SDT = tk.StringVar()

form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Username").grid(row=1, column=0)
tk.Entry(form_frame, textvariable=Username).grid(row=1, column=1)

tk.Label(form_frame, text="Passw").grid(row=2, column=0)
tk.Entry(form_frame, textvariable=Passwo).grid(row=2, column=1)

tk.Label(form_frame, text="Fullname").grid(row=3, column=0)
tk.Entry(form_frame, textvariable=Fullname).grid(row=3, column=1)

tk.Label(form_frame, text="Giới tính").grid(row=3, column=0)
tk.Entry(form_frame, textvariable=gioit).grid(row=3, column=1)

tk.Label(form_frame, text="Bithday").grid(row=4, column=0)
tk.Entry(form_frame, textvariable=Birthday).grid(row=4, column=1)

tk.Label(form_frame, text="Email").grid(row=5, column=0)
tk.Entry(form_frame, textvariable=Email).grid(row=5, column=1)

tk.Label(form_frame, text="SDT").grid(row=6, column=0)
tk.Entry(form_frame, textvariable=SDT).grid(row=6, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Thêm", command=themnv).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Xóa", command=xoanv).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Sửa", command=update).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Làm mới", command=showds).grid(row=0, column=3, padx=5)

view = ttk.Treeview(root, columns=("MATV","Username","Password","Fullname","Gioi tinh","Birthday","Email","SDT"), show="headings")
view.pack(fill=tk.BOTH, expand=True)

for col in view["columns"]:
    view.heading(col, text=col)
showds()

root.mainloop()
conn.close()