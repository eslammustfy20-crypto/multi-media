# يوسف بليغ حمدي


from tkinter import *

root = Tk()
root.title("صفحة تسجيل الدخول")      
root.configure(bg="#e5e5e5")
root.geometry("420x360")
root.resizable(False, False)

root.option_add("*Font", "Arial 11")

shadow = Frame(root, bg="#d0d0d0", bd=0, highlightthickness=0)
shadow.place(relx=0.5, rely=0.5+0.01, anchor="c", width=360, height=280)

card = Frame(root, bg="white", bd=0, highlightthickness=0)
card.place(relx=0.5, rely=0.5, anchor="c", width=360, height=280)
card.lift()

title_label = Label(card, text="صفحة تسجيل الدخول", bg="white", fg="#243447", font=("Arial", 16, "bold"))
title_label.pack(pady=(20, 10))

content = Frame(card, bg="white")
content.pack(padx=30, pady=(0, 20), fill="both", expand=True)

name_label = Label(content, text="الاسم", bg="white", anchor="e")
name_entry = Entry(content, justify="right")

email_label = Label(content, text="البريد الإلكتروني", bg="white", anchor="e")
email_entry = Entry(content, justify="right")

password_label = Label(content, text="كلمة المرور", bg="white", anchor="e")
password_entry = Entry(content, show="•", justify="right")

name_label.grid(row=0, column=1, sticky="e", pady=5)
name_entry.grid(row=0, column=0, sticky="we", pady=5, padx=(0, 10))

email_label.grid(row=1, column=1, sticky="e", pady=5)
email_entry.grid(row=1, column=0, sticky="we", pady=5, padx=(0, 10))

password_label.grid(row=2, column=1, sticky="e", pady=5)
password_entry.grid(row=2, column=0, sticky="we", pady=5, padx=(0, 10))

content.columnconfigure(0, weight=1)

buttons_frame = Frame(card, bg="white")
buttons_frame.pack(padx=30, pady=(0, 20), fill="x")

def on_login():
    print("Login clicked")

def on_cancel():
    root.destroy()

login_btn = Button(buttons_frame, text="تسجيل الدخول", bg="#2f80ed", fg="white",
                   activebackground="#266ad1", activeforeground="white", bd=0,
                   padx=20, pady=8, font=("Arial", 11, "bold"))

cancel_btn = Button(buttons_frame, text="إلغاء", bg="#f2f2f2", fg="#333333",
                    activebackground="#e0e0e0", activeforeground="#333333", bd=0,
                    padx=20, pady=8, font=("Arial", 11))

login_btn.configure(command=on_login)
cancel_btn.configure(command=on_cancel)

cancel_btn.pack(side="right", padx=(0, 10))
login_btn.pack(side="right")

root.mainloop()

