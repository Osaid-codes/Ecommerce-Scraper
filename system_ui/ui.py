import os
import json
import time
from tkinter import *
from PIL import Image,ImageTk
from scraper.flipkart import flipkart_products_data
from scraper.amazon import amazon_product_data

window = Tk()
window.title("Product Comparison")
window.config(pady=30,padx=30)

amzn = Image.open("amazon.png")
amzn = amzn.resize((390 , 100))
amazon_img = ImageTk.PhotoImage(amzn)

fpkt = Image.open("flipkart.png")
fpkt = fpkt.resize((390 , 50))
fpkt_img = ImageTk.PhotoImage(fpkt)

def searched_alphabets() :

    print(f"Search button clicked")
    alphabets = search_entry.get()

    flipkart_products_data(alphabets)
    print(f"flipkart.py opens web driver")

    time.sleep(2)
    amazon_product_data(alphabets)
    print(f"amazon.py opens web driver")

    new_ones = alphabets.replace(f"{alphabets}", f"{'_'.join(alphabets.split())}")
    file_path2 = f"../sdata_files/{new_ones}amzn.json"
    file_path = f"../sdata_files/{new_ones}fpkt.json"

    while not os.path.exists(file_path) :
        print("Waiting for file to be created...")
        time.sleep(2)  # check every 2 seconds
    while not os.path.exists(file_path2):
        print("Waiting for the file to be created...")
        time.sleep(2)
    print("File created, now collaborating...")
    collaborate_files(alphabets)


# ------------------------------- Buttons --------------------------------- #
amazon_btn = Button(
    image=amazon_img,
    highlightthickness=0,
    bd=0,
    border=0,
    cursor="hand2"
)
amazon_btn.grid(column=1,row=1,columnspan=2)

flipkart_btn = Button(
    image=fpkt_img,
    highlightthickness=0,
    bd=0,
    border=0,
    cursor="hand2",
)
flipkart_btn.grid(column=0 , row=1 , columnspan=1)

search_btn = Button(
    text="🔍 Search",
    bd=0,
    highlightthickness=0,
    bg="#4169E1",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    cursor="hand2",
    command=searched_alphabets,
)
search_btn.grid(column=2,row=0)
search_btn.config(width=30,height=1)


# ------------------------------- Entry  --------------------------------- #

search_entry = Entry(
    width=66,
    bd=0,
    bg="#f8f8f8",
    font=("Segoe UI", 18),
)
search_entry.insert(0,"Search Products")
search_entry.grid(column=0,row=0,columnspan=2)
# ------------------------------ Open Files ---------------------------------- #

def collaborate_files(alphabets) :

    print(f"Accessed Collaborate files with name {alphabets}")
    cng_files = alphabets.replace(f"{alphabets}" , f"{'_'.join(alphabets.split())}")

    text_box.delete(1.0,END)
    chart_box.delete(1.0,END)

    with open(f"../sdata_files/{cng_files}amzn.json" , "r" , encoding="utf-8") as files :
        a_data = json.load(files)
        chart_box.insert(END, "\n===== AMAZON RESULTS =====\n\n")

        for products in a_data :
            chart_box.insert(
                END,
                f"{products[0]}\n {products[1]}\n {'-'*80}\n"
            )

    with open(f"../sdata_files/{cng_files}fpkt.json", "r", encoding="utf-8") as files:
        f_data = json.load(files)
        text_box.insert(END, "\n===== FLIPKART RESULTS =====\n\n")

        for products in f_data:
            text_box.insert(
                END,
                f"{products[0]}\n {products[1]}\n {'-'*80}\n"
            )

# ------------------------------- Output Box  --------------------------------- #

text_box = Text(window, width=96, height=10 ,font=("Segoe UI", 18) )
text_box.grid(column=0 , row=2 , columnspan=3)

scroll_box = Scrollbar(window)
scroll_box.grid(column=3 , row=2 )

text_box.config(yscrollcommand=scroll_box.set)
scroll_box.config(command=text_box.yview)

chart_box = Text(window , width=96 , height=10 , font=("Segoe UI" , 18))
chart_box.grid(column=0 , row=3 , columnspan=3)

window.mainloop()