import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from api import Api

class Ui:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Currency converter")
        self.root.geometry("400x400")
        self.api = Api()
        self.currencies = ['usd','egp','eur']
        self.label = ttk.Label(self.root,text="Converted value")
        self.textbox = ttk.Entry(self.root)
        self.src = ttk.Combobox(self.root,values=self.currencies)
        self.dest = ttk.Combobox(self.root,values=self.currencies)
        self.button = ttk.Button(self.root,text="convert",command= self.onclick)
        self.textbox.pack()
        self.label.pack()
        self.src.pack()
        self.dest.pack()
        self.button.pack()
    
    def run(self):
        self.root.mainloop()

    def onclick(self):
        src,dest,value = self.extract_values()
        if value == None:
            return
        rate = self.api.request_rate(src,dest)
        if rate == None:
            self.message_warning("an API error occurred try again later.")
            return
        self.convert(value,rate)

    def extract_values(self):
        src = self.src.get()
        dest = self.dest.get()
        value = self.textbox.get()
        return self.validate(src,dest,value)
    
    def validate(self,src,dest,value):
        if src == "" or dest =="":
            self.message_warning("please choose the curruncies to convert")
            return "","",None
        if not(src in self.currencies) or not(dest in self.currencies):
            self.message_warning("please choose a valid currency")
            return "","",None
        if value == "":
            self.message_warning("please enter a number")
            return src,dest,None
        try:
            value = float(value)
        except ValueError:
            self.message_warning("please enter a number")
            return src,dest,None
        if value < 0:
            self.message_warning("please enter a positive number")
            return src,dest,None
        return src,dest,value

    def convert(self,val,rate):
        self.label['text'] = f'{(val*rate):.2f}'

    def message_warning(self,msg):
        messagebox.showinfo("Message",msg,icon='warning')
    