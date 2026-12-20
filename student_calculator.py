
import tkinter as tk

root = tk.Tk()
root.title("Student Smart Calculator")
root.geometry("500x780")
root.resizable(False, False)

# 1. Frame
main_frame = tk.Frame(root, padx=15, pady=10)
main_frame.pack()

tk.Label(main_frame, text="Student Smart Calculator",
         font=("Arial", 16, "bold")).pack(pady=5)

# 2. Message
instruction = tk.Message(
    main_frame,
    text="Enter two numbers and select an operation.",
    width=400
)
instruction.pack()

# Original Label and Entry widgets
tk.Label(main_frame, text="Number 1").pack()
num1 = tk.Entry(main_frame)
num1.pack()

tk.Label(main_frame, text="Number 2").pack()
num2 = tk.Entry(main_frame)
num2.pack()

# 3. Radiobutton
operation = tk.StringVar(value="Add")

tk.Label(main_frame, text="Select Operation").pack()

tk.Radiobutton(main_frame, text="Add",
               variable=operation, value="Add").pack()

tk.Radiobutton(main_frame, text="Subtract",
               variable=operation, value="Subtract").pack()

tk.Radiobutton(main_frame, text="Multiply",
               variable=operation, value="Multiply").pack()

tk.Radiobutton(main_frame, text="Divide",
               variable=operation, value="Divide").pack()

result = tk.Label(main_frame, text="Result:")
result.pack(pady=5)


def calculate():
    try:
        v1 = float(num1.get())
        v2 = float(num2.get())

        if operation.get() == "Add":
            answer = v1 + v2
        elif operation.get() == "Subtract":
            answer = v1 - v2
        elif operation.get() == "Multiply":
            answer = v1 * v2
        else:
            if v2 == 0:
                result.config(text="Cannot divide by zero")
                return
            answer = v1 / v2

        result.config(text="Result: " + str(answer))

    except ValueError:
        result.config(text="Please enter valid numbers")


def clear():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    result.config(text="Result:")


# Original Button
tk.Button(main_frame, text="Calculate",
          command=calculate).pack(pady=4)

# 4. Checkbutton
show_tip = tk.BooleanVar()

def display_tip():
    if show_tip.get():
        tip_label.config(text="Check your numbers before calculating.")
    else:
        tip_label.config(text="")

tk.Checkbutton(main_frame, text="Show Study Tip",
               variable=show_tip,
               command=display_tip).pack()

tip_label = tk.Label(main_frame, text="")
tip_label.pack()

# 5. Listbox
tk.Label(main_frame, text="Available Operations").pack()

operation_list = tk.Listbox(main_frame, height=4, width=20)

for item in ["Addition", "Subtraction",
             "Multiplication", "Division"]:
    operation_list.insert(tk.END, item)

operation_list.pack()

# 6. Spinbox
tk.Label(main_frame, text="Select Semester").pack()

semester = tk.Spinbox(main_frame, from_=1, to=8, width=8)
semester.pack()

# 7. Scale
tk.Label(main_frame, text="Confidence Level").pack()

confidence = tk.Scale(main_frame, from_=1, to=10,
                      orient=tk.HORIZONTAL)
confidence.pack()

# 8. Text
tk.Label(main_frame, text="Your Notes").pack()

notes = tk.Text(main_frame, height=2, width=35)
notes.pack()

# 9. Canvas
canvas = tk.Canvas(main_frame, width=150,
                   height=35, bg="lightblue")
canvas.pack(pady=5)

canvas.create_text(75, 17, text="Keep Learning!")

# 10. Menu
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Clear", command=clear)
file_menu.add_command(label="Exit", command=root.destroy)

menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)

root.mainloop()
