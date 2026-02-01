import tkinter as tk
import os

def open_nhanvien():
    os.system("python tab_qlnv.py")

def open_thanhvien():
    os.system("python tab_qltv.py")
    
def open_loaisp():
    os.system("python tab_qlloaisp.py")
    
def open_sp():
    os.system("python tab_qlsp.py")

def open_tintuc():
    os.system("python tab_qltt.py")

def open_binhluan():
    os.system("python tab_qlbl.py")

root = tk.Tk()
root.title("Menu quản lý tiệm bánh")
root.geometry("300x200")

btn1 = tk.Button(root, text="Quản lý Nhân viên", command=open_nhanvien, width=25)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="Quản lý Thành Viên", command=open_nhanvien, width=25)
btn2.pack(pady=10)

btn3 = tk.Button(root, text="Quản lý loại sản phẩm", command=open_loaisp, width=25)
btn3.pack(pady=10)

btn4 = tk.Button(root, text="Quản lý sản phẩm", command=open_sp, width=25)
btn4.pack(pady=10)

btn5 = tk.Button(root, text="Quản lý tin tức", command=open_tintuc, width=25)
btn5.pack(pady=10)

btn6 = tk.Button(root, text="Quản lý bình luận", command=open_binhluan, width=25)
btn6.pack(pady=10)

btn7 = tk.Button(root, text="Thoát ứng dụng", command=root.destroy)
btn7.pack(pady=10)

root.mainloop()