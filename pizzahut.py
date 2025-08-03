from tkinter import*
from tkinter.ttk import*
root = Tk()

root.geometry("400x400")


def order():
    
    quantity = str(entry.get())

    newlabel = Label(root, text  = "You have placed and order for "+ str(quantity) +" " + str(Pizza.get()) + " Pizzas")
    newlabel.place(x = 100, y = 350)
    print(Pizza)

Label1 = Label(root, text = "Choose a Pizza", background  = "Light grey", foreground = "Black")

Label1.grid(row = 0, column=0, pady = 15, padx=15)

Pizza = StringVar()


combobox = Combobox(root,textvariable=Pizza, width = 20)

combobox.grid(row = 0, column=1, pady = 15)

combobox["values"] = ("Margharita", "Chicken", "Chilli Cheese", "Veggie", "BBQ")


Label2 = Label(root, text = "Select Quantity", background="Light grey", foreground= "Black")
Label2.grid(row = 1, column=0)


entry = Entry(root, width = 10)
entry.grid(row = 1, column= 1)

btn = Button(root, text = "Place Order", command = order)

btn.place(x = 160, y = 300)



root.mainloop()