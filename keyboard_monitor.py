import tkinter as tk

def key_pressed(event):
    text_box.insert(tk.END, f"Key Pressed: {event.keysym}\n")

window = tk.Tk()
window.title("Keyboard Event Monitor")
window.geometry("500x400")

label = tk.Label(window, text="Press any key inside this window")
label.pack(pady=10)

text_box = tk.Text(window, height=15, width=50)
text_box.pack(pady=10)

window.bind("<Key>", key_pressed)

window.mainloop()