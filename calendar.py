import tkinter as tk
app = tk.Tk()
app.title('UB Calendar')
app.geometry('400x400')
app.config(bg = 'white')
calendar = tk.Label (app, text = 'Calendar 2026', font = ('Oswald', 18), bg = 'white')
one_month = tk.Label(app, text = 'January', font = ('Oswald', 18), bg = 'white')
app.mainloop()
