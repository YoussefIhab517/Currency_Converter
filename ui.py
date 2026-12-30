import tkinter as tk
from tkinter import ttk
from api import Api

class Ui:
    def __init__(self):
        root = tk.Tk()
        root.title("Currency converter")
        root.geometry("400x400")
        self.currencies = ['usd','egp','eur']   
        self.label = tk.Label(root,text="Converted value")
        self.textbox = tk.Entry(root)
        self.src = ttk.Combobox(root,values=self.currencies)
        self.dest = ttk.Combobox(root,values=self.currencies)
        self.button = tk.Button(root,text="convert",command= lambda:self.onclick())
        self.textbox.pack()
        self.label.pack()
        self.src.pack()
        self.dest.pack()
        self.button.pack()
        root.mainloop()

    def onclick(self):
        src = self.src.get()
        dest = self.dest.get()
        value = float(self.textbox.get())
        url = f"https://api.frankfurter.dev/v2/rate/{src}/{dest}"
        api = Api()
        exchange_data = api.api_request(url)
        rate = exchange_data['rate']
        self.convert(value,rate)

    def convert(self,val,rate):
        self.label['text'] = f'{(val*rate):.2f}'