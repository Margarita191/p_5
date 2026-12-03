from tkinter import *
from tkinter import messagebox


# --- Обробник кнопки «Фото» ---
def show():
    global photo  # зберігаємо посилання, інакше зображення зникне
    try:
        photo = PhotoImage(file="11.gif")  # файл у тій самій папці, що й програма
        label6.configure(image=photo)
    except TclError:
        messagebox.showerror("Помилка", "Файл 11.gif не знайдено")


# --- Обробник кнопки «Про спеціальність» ---
def inf():
    s = edit4.get().strip().upper()  # введений код спеціальності
    if s in ("E7М", "E7M"):
        messagebox.showinfo(
            "Про спеціальність",
            edit4.get() + "\nСпеціальність E7 Математика\n"
            "Освітня програма Комп'ютерна математика")
    elif s in ("СОМ", "COM"):
        messagebox.showinfo(
            "Про спеціальність",
            edit4.get() + "\nСпеціальність 014 Середня освіта\n"
            "Освітня програма Середня освіта. Математика, інформатика")
    else:
        messagebox.showinfo(
            "Про спеціальність",
            edit4.get() + "\nТакої спеціальності на факультеті немає")


# --- Головне вікно ---
root = Tk()
root.title("Анкета")                    # заголовок вікна
root.geometry("450x600+500+100")        # розмір розширено для розміщення через grid
root["bg"] = "lavender"                 # колір вікна

# Прізвище
label1 = Label(root, text="Прізвище:", bg="lavender")
label1.grid(row=0, column=0, padx=10, pady=8)
edit1 = Entry(root, width=25)
edit1.grid(row=0, column=1, padx=10, pady=8)

# Ім'я
label2 = Label(root, text="Ім'я:", bg="lavender")
label2.grid(row=1, column=0, padx=10, pady=8)
edit2 = Entry(root, width=25)
edit2.grid(row=1, column=1, padx=10, pady=8)

# По батькові
label3 = Label(root, text="По батькові:", bg="lavender")
label3.grid(row=2, column=0, padx=10, pady=8)
edit3 = Entry(root, width=25)
edit3.grid(row=2, column=1, padx=10, pady=8)

# Прапорці статі
checkbutton1 = Checkbutton(root, text="ч", bg="lavender")
checkbutton1.grid(row=3, column=1, sticky=W, padx=10)
checkbutton2 = Checkbutton(root, text="ж", bg="lavender")
checkbutton2.grid(row=4, column=1, sticky=W, padx=10)

# Вибір курсу (перемикачі)
label4 = Label(root, text="Виберіть курс:", bg="lavender")
label4.grid(row=5, column=0, rowspan=4, padx=10)
result1 = IntVar()
result1.set(1)
for i in range(1, 5):
    Radiobutton(root, text=i, variable=result1, value=i,
                bg="lavender").grid(row=4 + i, column=1, sticky=W, padx=10)

# Спеціальність
label5 = Label(root, text="Спеціальність:", bg="lavender")
label5.grid(row=9, column=0, padx=10, pady=8)
edit4 = Entry(root, width=25)
edit4.grid(row=9, column=1, padx=10, pady=8)

# Кнопка «Про спеціальність»
button1 = Button(root, text="Про спеціальність", width=20, command=inf)
button1.grid(row=10, column=0, columnspan=2, pady=8)

# Мітка для фото (праворуч угорі)
label6 = Label(root, bg="lavender")
label6.grid(row=0, column=2, rowspan=4, padx=10, pady=8)

# Кнопка «Фото»
button2 = Button(root, text="Фото", width=20, command=show)
button2.grid(row=11, column=0, columnspan=2, pady=8)

root.mainloop()  # запуск циклу обробки подій
