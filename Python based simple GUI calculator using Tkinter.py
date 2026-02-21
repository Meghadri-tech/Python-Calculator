import tkinter as tk

#Base class

class calculator():
    def __init__(self,var1,var2):
        self.var1 = var1
        self.var2 = var2
    def sum(self):
        return self.var1 + self.var2
    def diff(self):
        if self.var1 > self.var2 :
            return self.var1 - self.var2
        else :
            return self.var2 - self.var1
    def product(self):
        return  self.var1 * self.var2
    def div(self):
        try:
            return  self.var1/self.var2
        except:
            return "Invalid division"
    def perc(self):
        try:
            return (self.var1/self.var2)*100
        except:
            return "invalid"

# GUI operations

def calculate(operation):
    try:
        a = int(entry1.get())
        b = int(entry2.get())
        op = calculator(a, b)

        if operation == "add":
            result = op.sum()
        elif operation == "sub":
            result = op.diff()
        elif operation == "mul":
            result = op.product()
        elif operation == "div":
            result = op.div()
        elif operation == "perc":
            result = str(op.perc()) + " %"

        result_label.config(text="Result: " + str(result))

    except:
        result_label.config(text="Enter valid numbers")

# Window appearance

root = tk.Tk()
root.title("Python based simple GUI calculator using Tkinter")
root.geometry("400x400")

# Inputs
tk.Label(root, text="Enter Number 1").pack()
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter Number 2").pack()
entry2 = tk.Entry(root)
entry2.pack()

# Buttons
tk.Button(root, text="+", command=lambda: calculate("add")).pack(pady=5)
tk.Button(root, text="-", command=lambda: calculate("sub")).pack(pady=5)
tk.Button(root, text="x", command=lambda: calculate("mul")).pack(pady=5)
tk.Button(root, text="/", command=lambda: calculate("div")).pack(pady=5)
tk.Button(root, text="%", command=lambda: calculate("perc")).pack(pady=5)

# Result label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
