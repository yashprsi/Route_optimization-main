from encodings.punycode import T
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import COMMAND, ROUND, messagebox
from tkinter import ttk
from tkinter import  filedialog
import webbrowser
import json
import tkintermapview
from tkintermapview import TkinterMapView
from tkinter import simpledialog
import os
import requests
import re
import random
import math
import openrouteservice
import polyline
import pandas as pd
from datetime import datetime


class App:
    def __init__(self):
        self.main_window = tk.Tk()
        self.main_window.attributes('-fullscreen', True)
        self.main_window.title("Logistics Optimization")

        screen_width = self.main_window.winfo_screenwidth()
        screen_height = self.main_window.winfo_screenheight()
        original_img = Image.open(r"app1\app1\logistics_mixed_background_1773587016920.png")
        resized_img = original_img.resize((screen_width, screen_height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized_img)
        self.bg_label = tk.Label(self.main_window, image=self.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)



#button 1
        self.route_button = tk.Button(self.main_window,text="Find Route", bg="red", fg="white", font=("impact", 14),command=self.product_info )
        self.route_button.place(x=75, y=470, width=220, height=40)
#button2
        about_button = tk.Label( self.main_window,text="ABOUT", font=("impact", 12),fg="white",bg ="black", cursor="hand2" )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.main_window, text="SERVICES",font=("impact", 12),fg="white", bg ="black", cursor="hand2")
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button4
        home_button = tk.Label(self.main_window,text="HOME", font=("impact", 12),fg="white",bg ="black",cursor="hand2" )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.dummy_function())
#button5
        self.contact_us = tk.Button( self.main_window,text="CONTACT US", bg="#C42B1E",      fg="white",font=("impact", 12),command=self.contact_us_page )
        self.contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.main_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)


        self.main_window.bind("<Escape>", lambda e: self.main_window.attributes("-fullscreen", False))

        self.main_window.mainloop()

    def dummy_function(self):
        print("Button clicked!")

    def services_fn (self):
        self.services_window = tk.Toplevel(self.main_window)
        self.services_window.attributes('-fullscreen',True)
        self.services_window.config(bg="black")

        self.bg_services_image = self.bg_image
        self.bg_services = tk.Label(self.services_window, image=self.bg_services_image)
        self.bg_services.place(x=0, y=0, relwidth=1, relheight=1)

        home_button = tk.Label(self.services_window,text="HOME", font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.services_window.destroy())

#button2
        about_button = tk.Label(self.services_window,text="ABOUT",font=("impact", 12),fg="white",  bg ="black",   cursor="hand2"  )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.services_window, text="SERVICES",font=("impact", 12), fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.dummy_function())
#button5
        self.contact_us = tk.Button(self.services_window, text="CONTACT US", bg="#C42B1E",  fg="white",font=("impact", 12),command=self.contact_us_page  )
        self.contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.services_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)



    def contact_us_page (self):
        self.contact_us_window = tk.Toplevel(self.main_window)
        self.contact_us_window.attributes('-fullscreen',True)
        self.contact_us_window.config(bg="black")

        self.bg_contact_us_image = self.bg_image
        self.bg_contact_us = tk.Label(self.contact_us_window, image=self.bg_contact_us_image)
        self.bg_contact_us.place(x=0, y=0, relwidth=1, relheight=1)

        home_button = tk.Label(self.contact_us_window,text="HOME", font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.contact_us_window.destroy())

#button2
        about_button = tk.Label(self.contact_us_window,text="ABOUT",font=("impact", 12),fg="white",  bg ="black",   cursor="hand2"  )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.contact_us_window, text="SERVICES",font=("impact", 12), fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button5
        self.contact_us = tk.Button(self.contact_us_window, text="CONTACT US", bg="#C42B1E",  fg="white",font=("impact", 12),command=self.dummy_function   )
        self.contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.contact_us_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)





    def about_us(self):
        self.about_us_window = tk.Toplevel(self.main_window)
        self.about_us_window.attributes('-fullscreen',True)
        self.about_us_window.config(bg="black")

        self.bg_about_image = self.bg_image
        self.bg_about_label = tk.Label(self.about_us_window, image=self.bg_about_image)
        self.bg_about_label.place(x=0, y=0, relwidth=1, relheight=1)

#BUTTON1
        home_button = tk.Label(self.about_us_window,text="HOME", font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.about_us_window.destroy())

#button2
        about_button = tk.Label(self.about_us_window,text="ABOUT",font=("impact", 12),fg="white",  bg ="black",   cursor="hand2"  )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.dummy_function())
#button3
        services_button = tk.Label(self.about_us_window, text="SERVICES",font=("impact", 12), fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button5
        self.contact_us = tk.Button(self.about_us_window, text="CONTACT US", bg="#C42B1E",  fg="white",font=("impact", 12),command=self.contact_us_page  )
        self.contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.about_us_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)



    def product_info (self):
        self.product_window = tk.Toplevel()
        self.product_window.attributes('-fullscreen', True)
        self.product_window.title("Logistics Optimization")

        self.product_bg_image = self.bg_image
        self.product_bg_label = tk.Label(self.product_window, image=self.product_bg_image)
        self.product_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.orders_data = [] 

        upload_btn = tk.Button(self.product_window, text="📤 Upload Excel File", font=("impact", 12), command=self.upload_excel)
        upload_btn.place(x=500 ,y=370 ,width=600 , height =30) 

        select_vehicle_btn = tk.Button(self.product_window, text="SELECT VEHICLE",bg="#C42B1E",  fg="white", font=("impact", 14), command=self.select_vehicle_and_close)
        select_vehicle_btn.place(x=660 ,y=460 ,width=300 , height =40) 
        

        home_button = tk.Label(self.product_window,text="HOME", font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.product_window.destroy())

#button2
        about_button = tk.Label(self.product_window,text="ABOUT",font=("impact", 12),fg="white",  bg ="black",   cursor="hand2"  )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.product_window, text="SERVICES",font=("impact", 12), fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button5
        self.contact_us = tk.Button(self.product_window, text="CONTACT US", bg="#C42B1E",  fg="white",font=("impact", 12),command=self.contact_us_page  )
        self.contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.product_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)



    def select_vehicle_and_close(self):
        self.product_window.destroy()
        self.vehicle()


    def upload_excel(self):
        file_path = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel files", "*.xlsx *.xls")]
        )

        if not file_path:
            return  # User cancelled

        try:
            df = pd.read_excel(file_path)
            df.columns = df.columns.str.strip().str.lower()

            required_cols = {"order id", "length", "breadth", "height","weight","stackable","quantity"}
            if not required_cols.issubset(df.columns):
                messagebox.showerror("Invalid Format", f"Excel must contain columns: {', '.join(required_cols)}",)
                return

            
                

            self.orders_data = []

            for _, row in df.iterrows():
                length = float(row["length"])
                breadth = float(row["breadth"])
                height = float(row["height"])
                actual_weight = float(row["weight"])
                quantity =int(row["quantity"])

    # 🚛 Calculate volumetric weight using divisor for road freight (5000)
                volume_cm3 = length * breadth * height
                volumetric_weight = volume_cm3 / 5000
                total_volume_m3 =  (volume_cm3 * quantity )/1000000
                total_load =actual_weight * quantity


                chargeable_weight = max(volumetric_weight , actual_weight)

                self.orders_data.append({
                    "order_id": row["order id"],
                    "length": float(row["length"]),
                    "breadth": float(row["breadth"]),
                    "height": float(row["height"]),
                    "stackable": str(row["stackable"]).strip().lower() in ["yes", "true", "1"],
                    "weight" :float(row["weight"]),
                    "quantity" :int(row["quantity"]),
                    "total_volume_m3":round(total_volume_m3,3),
                    "total_load_kg" :round(total_load,3),
                    "volumetric load": round(volumetric_weight, 3),
                    "chargeable_weight":round(chargeable_weight ,3),
                    

                })
            print("\n📦 All Order Data:")
            for order in self.orders_data:
                print(order)

            total_weight_all = sum(order["total_load_kg"] for order in self.orders_data)
            total_volume_all = sum(order["total_volume_m3"] for order in self.orders_data)

            print(f"\n📦 Total Load Summary:")
            print(f"Total Weight: {total_weight_all:.2f} kg")
            print(f"Required Vehicle Volume: {total_volume_all:.2f} m³ (after constraints)")

            is_stackable = all(order["stackable"] for order in self.orders_data)
            usable_factor = 0.7 if is_stackable else 0.45

            fleet = [
            {"type": "bike", "volume": 0.3, "payload": 50},
            {"type": "auto_rickshaw", "volume": 2, "payload": 400},
            {"type": "minivan", "volume": 5, "payload": 800},
            {"type": "Tata ace", "volume": 7, "payload": 1200},
            {"type": "Tempo", "volume": 10, "payload": 2000},
            {"type": "light commercial vehicle", "volume": 15, "payload": 3000},
            {"type": "Medium truck", "volume": 22, "payload": 6000},
            {"type": "Large truck", "volume":60, "payload": 16000},
            {"type": "Trailer", "volume": 120, "payload": 40000}
            
            ]
            fleet = sorted(fleet, key=lambda v: (v["volume"], v["payload"]))
            selected = None
            fleet_msg = "🚛 Vehicle Options:\n"
            for vehicle in fleet:
                usable_vol = vehicle["volume"] * usable_factor

                if usable_vol >= total_volume_all and vehicle["payload"] >= total_weight_all:
                    selected = vehicle
                    break
                

            result_msg = f"📦 Total Weight: {total_weight_all:.2f} kg\n📐 Total Volume: {total_volume_all:.2f} m³\n"
            result_msg += f"🧱 Stackability: {'Stackable (70%)' if is_stackable else 'Non-Stackable (45%)'}\n\n"
            
            result_msg += f"\n✅ Optimal Vehicle: {selected['type']} \nVehicle Volume = {selected['volume']} , Vehicle Load = {selected['payload']}" if selected else "\n❌ No suitable vehicle found."

            messagebox.showinfo("✅ Success", f"{result_msg}\n\n📥 File will now be downloaded.")
        
            self.save_orders_to_excel_auto()

        except Exception as e:
            messagebox.showerror("❌ Error", f"Error reading Excel file:\n{str(e)}")
 
 
    def save_orders_to_excel_auto(self):
        if not hasattr(self, 'orders_data') or not self.orders_data:
            messagebox.showwarning("⚠️ No Data", "No order data found to save.")
            return

        try:
         # Save automatically to Downloads with timestamp
            downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_path = os.path.join(downloads_path, f"processed_orders_{timestamp}.xlsx")

            df = pd.DataFrame(self.orders_data)
            df.to_excel(file_path, index=False)

            messagebox.showinfo("📁 Downloaded", f"File saved to Downloads:\n{file_path}")
            self.vehicle()
        except Exception as e:
            messagebox.showerror("❌ Error", f"Failed to save Excel file:\n{str(e)}")




    def vehicle(self) :
        self.vehicle_window = tk.Toplevel()
        self.vehicle_window.attributes('-fullscreen', True)
        self.vehicle_window.title("Logistics Optimization")

        self.vehicle_bg_image = self.bg_image
        self.vehicle_bg_label = tk.Label(self.vehicle_window, image=self.vehicle_bg_image)
        self.vehicle_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        vehical_type = tk.Label(self.vehicle_window,text="TYPE OF VEHICLE",font=("impact", 14),fg="white",  bg ="black",   cursor="hand2"  )
        vehical_type.place(x=100, y=320)

        Totalload = tk.Label(self.vehicle_window,text="TOTAL LOAD (Kg)",font=("impact", 14),fg="white",  bg ="black",   cursor="hand2"  )
        Totalload.place(x=100, y=390)

        volume_label = tk.Label(self.vehicle_window, text="TOTAL VOLUME (m³)", font=("impact", 14), fg="white", bg="black")
        volume_label.place(x=100, y=460)

        self.volume_input = tk.Entry(self.vehicle_window)
        self.volume_input.place(x=300, y=460, width=100)
                
        self.vehicle_options = ["Truck", "Van", "Bike", "Mini Truck"]
        self.vehicle_capacity_map = {"Truck": 25000, "Van": 500, "Bike": 100, "Mini Truck": 4000}
        self.vehicle_volume_map = {"Truck": 90.0, "Van": 30.0, "Bike": 10.0, "Mini Truck": 60.0}

        self.vehicle_type = tk.StringVar()
        self.vehicle_dropdown = ttk.Combobox(self.vehicle_window, textvariable=self.vehicle_type, values=self.vehicle_options, state="readonly")
        self.vehicle_dropdown.place(x=300, y=320, width=150)
        self.vehicle_dropdown.set("Truck")  

        
        self.load_input = tk.Entry(self.vehicle_window)
        self.load_input.place(x=300, y=390, width=100)

        
        self.load_input.configure(validate="key", validatecommand=(self.vehicle_window.register(self.validate_integer), '%P'))
        self.volume_input.configure(validate="key", validatecommand=(self.vehicle_window.register(self.validate_float), '%P'))
        

 #BUTTON 1
        check_button = tk.Button(self.vehicle_window, text="SUBMIT",bg="#C42B1E",  fg="white",font=("impact", 12),command=self.check_load)
        check_button.place(x=255, y=560 , width=150 , height=40 )

        


#button2
        about_button = tk.Label( self.vehicle_window,text="ABOUT", font=("impact", 12),fg="white",bg ="black", cursor="hand2" )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.vehicle_window, text="SERVICES",font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button4
        home_button = tk.Label(self.vehicle_window,text="HOME", font=("impact", 12),fg="white",bg ="black",cursor="hand2"   )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.vehicle_window.destroy())
#button5
        contact_us = tk.Button( self.vehicle_window,text="CONTACT US", bg="#C42B1E", fg="white",font=("impact", 12),command=self.contact_us_page  )
        contact_us.place(x=1085, y=40, width=90, height=30)
#button 6
        exit_button =tk.Button(self.vehicle_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)


   

    def validate_integer(self, value):
        return value.isdigit() or value == ""

    def validate_float(self,value):
        try:
           float(value)
           return True
        except ValueError:
           return value == ""

    def check_load(self):
        
       vehicle = self.vehicle_type.get()
       weight_capacity = self.vehicle_capacity_map.get(vehicle, 0)
       volume_capacity = self.vehicle_volume_map.get(vehicle, 0)

       try:
           load = int(self.load_input.get())
           volume = float(self.volume_input.get())
       except ValueError:
            messagebox.showerror("Invalid Input", "Enter valid numbers for weight and volume.", parent=self.vehicle_window)
            self.vehicle_window.focus_force()
            return

       if load > weight_capacity and volume > volume_capacity:
                  msg = f"Both weight ({load}kg > {weight_capacity}kg) and volume ({volume}m³ > {volume_capacity}m³) exceeds limits."
       elif load > weight_capacity:
                  msg = f"Weight ({load}kg) exceeds {vehicle} limit ({weight_capacity}kg)."
       elif volume > volume_capacity:
                  msg = f"Volume ({volume}m³) exceeds {vehicle} limit ({volume_capacity}m³)."
       else:
                 msg = f"Load OK. {load}kg and {volume}m³ within {vehicle} capacity."
                 
       self.selected_vehicle = vehicle
       self.selected_load = load
       self.selected_volume = volume         
                 

       if "exceeds" in msg:
                 messagebox.showerror("Overload", msg, parent=self.vehicle_window)
       else:
                 messagebox.showinfo("OK", msg, parent=self.vehicle_window)
                 self.vehicle_window.destroy()
                 self.locations()

       





    def locations (self):

        self.location_window = tk.Toplevel()
        self.location_window.attributes('-fullscreen', True)
        self.location_window.title("Logistics Optimization")

        self.location_bg_image = self.bg_image
        self.location_bg_label = tk.Label(self.location_window, image=self.location_bg_image)
        self.location_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.location_count_entry = tk.Entry(self.location_window, font=("Arial", 14))
        self.location_count_entry.place(x=400 , y =340)
        self.location_count_entry.insert(0, "5")  # Default value

        add_location_button = tk.Button(self.location_window, text="ADD LOCATIONS", font=("Arial", 14), bg="#C42B1E", fg="white", command=self.open_map)
        add_location_button.place(x= 200 , y =500)



        
        exit_button =tk.Button(self.location_window , text = "EXIT" ,bg ="black" ,fg="white" ,font=("impact",12),command =self.main_window.destroy)
        exit_button.place(x=710 ,y=40 ,width=60, height=30)

        #button2
        about_button = tk.Label( self.location_window,text="ABOUT", font=("impact", 12),fg="white",bg ="black", cursor="hand2" )
        about_button.place(x=1005, y=40)
        about_button.bind("<Button-1>", lambda e: self.about_us())
#button3
        services_button = tk.Label(self.location_window, text="SERVICES",font=("impact", 12),fg="white", bg ="black", cursor="hand2"  )
        services_button.place(x=905, y=40)
        services_button.bind("<Button-1>", lambda e: self.services_fn())
#button4
        home_button = tk.Label(self.location_window,text="HOME", font=("impact", 12),fg="white",bg ="black",cursor="hand2"   )
        home_button.place(x=815, y=40)
        home_button.bind("<Button-1>", lambda e: self.location_window.destroy())
#button5
        contact_us = tk.Button( self.location_window,text="CONTACT US", bg="#C42B1E", fg="white",font=("impact", 12),command=self.contact_us_page  )
        contact_us.place(x=1085, y=40, width=90, height=30)

        

   

    def open_map(self):
        try:
            self.max_locations = int(self.location_count_entry.get())
            if self.max_locations < 1:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number of locations (>= 1).")
            return

        self.selected_locations = []

        self.map_window = tk.Toplevel()
        self.map_window.attributes('-fullscreen', True)
        self.map_window.title("Select Locations")

        
    

        self.map_widget = TkinterMapView(self.map_window, width=1260, height=720, corner_radius=0)
        self.map_widget.set_position(28.6139, 77.2090)  # Default: Delhi
        self.map_widget.set_zoom(6)
        self.map_widget.place(x=20 , y=20)

        self.map_widget.add_left_click_map_command(self.on_map_click)

        self.submit_button = tk.Button(self.map_window, text="SUBMIT", bg="black", fg="white", font=("Arial", 14), command=self.save_locations)
        self.submit_button.place(x=1000, y=20)

        self.search_entry = tk.Entry(self.map_window, font=("Arial", 14))
        self.search_entry.place(x=100, y=40, width=200, height=30)

        self.search_button = tk.Button(self.map_window, text="Search", bg="black", fg="white", font=("Arial", 14),command=self.search_location)
        self.search_button.place(x=100, y=120, width=200, height=30)




    def on_map_click(self, coords):
        if len(self.selected_locations) >= self.max_locations:
            self.map_window.attributes('-topmost', False)
            messagebox.showinfo("Done", f"All {self.max_locations} locations selected.")
            self.map_window.attributes('-topmost', True)
            return

        lat, lon = coords

        # Combined input dialog
        info = simpledialog.askstring(
            "Location Info",
            f"Enter name and delivery type (fast/slow) separated by comma:\nExample: Warehouse A, fast",
            parent=self.map_window

        )

        if not info or "," not in info:
            
            messagebox.showerror("Invalid Input", "Please enter in 'Name, Type' format.")
            self.map_window.attributes('-topmost', True)
      
            return

        name, delivery_type = map(str.strip, info.split(",", 1))

        if delivery_type.lower() not in ("fast", "slow"):
            self.map_window.attributes('-topmost', False)
            messagebox.showerror("Invalid Delivery Type", "Delivery type must be 'fast' or 'slow'.")
            self.map_window.attributes('-topmost', True)
            return

        location_info = {
            "name": name,
            "lat": lat,
            "lon": lon,
            "delivery_type": delivery_type.lower()
        }

        self.selected_locations.append(location_info)
        self.map_widget.set_marker(lat, lon, text=name)


    def search_location(self):
        query = self.search_entry.get()
        if not query:
            messagebox.showerror("Error", "Please enter a location to search.", parent=self.map_window)
            return

        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": query,
            "format": "json",
            "limit": 1
        }

        try:
            response = requests.get(url, params=params, headers={"User-Agent": "TkinterMapApp"})
            data = response.json()
        except Exception as e:
            messagebox.showerror("Error", f"Network or lookup failed:\n{str(e)}", parent=self.map_window)
            return

        if not data:
            messagebox.showerror("Not Found", "Location could not be found. Try a more specific name.", parent=self.map_window)
            return

        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])
        display_name = data[0]["display_name"]

        if len(self.selected_locations) >= self.max_locations:
            return

        self.map_widget.set_position(lat, lon)
        self.map_widget.set_zoom(12)

        info = simpledialog.askstring(
            "Location Info",
            f"Found: {display_name}\n\nEnter name and delivery type (fast/slow) separated by comma:\nExample: Delhi Hub, fast",
            parent=self.map_window
        )

        if not info or "," not in info:
           return

        name, delivery_type = map(str.strip, info.split(",", 1))
        if delivery_type.lower() not in ("fast", "slow"):
            messagebox.showerror("Invalid Delivery Type", "Delivery type must be 'fast' or 'slow'.", parent=self.map_window)
            return

        self.map_widget.set_position(lat, lon)
        self.map_widget.set_zoom(12)
        self.map_widget.set_marker(lat, lon, text=name)

        location_info = {
            "name": name,
            "lat": lat,
            "lon": lon,
            "delivery_type": delivery_type.lower()
        }
        self.selected_locations.append(location_info)

    def save_locations(self):
        if len(self.selected_locations) != self.max_locations:
            messagebox.showwarning("Incomplete", f"Please select exactly {self.max_locations} locations before submitting.", parent=self.map_window)
            return

        downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
        base_name = "location"
        extension = ".json"
        file_path = os.path.join(downloads_folder, base_name + extension)

        count = 1
        while os.path.exists(file_path):
            file_path = os.path.join(downloads_folder, f"{base_name} ({count}){extension}")
            count += 1

        with open(file_path, "w") as f:
            json.dump(self.selected_locations, f, indent=4)

        
        loaded_locations = self.load_latest_location_file()

        if loaded_locations:
            print("✅ Confirmed Saved Locations:")
            for loc in loaded_locations:
                print(f"- {loc['name']} at ({loc['lat']}, {loc['lon']}) - {loc['delivery_type']}")


            raw_matrix = self.get_ors_distance_matrix(loaded_locations, api_key="5b3ce3597851110001cf62487cf95d8f3f7c40d1910f1f37323147f5")
            traffic_cost_matrix = self.build_cost_matrix_ors(raw_matrix, len(loaded_locations))
            if not raw_matrix:
                 print("❌ Failed to fetch ORS distance matrix.")
                 return
            if not traffic_cost_matrix:
                 print("❌ Failed to build cost matrix.")
                 return



            print("\n📊 ORS Cost Matrix:")
            for i, row in enumerate(traffic_cost_matrix):
                for j, cost in enumerate(row):
                     if i != j:
                         print(f"{loaded_locations[i]['name']} → {loaded_locations[j]['name']}: "
                         f"{cost['distance']/1000:.2f} km, "
                         f"{cost['duration']/60:.1f} min")

        optimized_route ,opt_cost= self.optimize_with_time_windows(
        loaded_locations,
        traffic_cost_matrix,
        cost_type="distance"

          )

        if not optimized_route:
            print("❌ Optimization failed.")
            return

        

        print("\n🚚 Optimized Route with Delivery Priority:")
        for idx in optimized_route:
            print(f"→ {loaded_locations[idx]['name']} ({loaded_locations[idx]['lat']}, {loaded_locations[idx]['lon']})")

# --- 🔽 Open route in Google Maps ---
        costra = opt_cost/1000
        print(f"Total Journey = {costra}KM")
        messagebox.showinfo("Route Cost", f"Total Distance Cover: {costra:.2f} KM", parent=self.map_window)

        self.open_route_in_google_maps(optimized_route, loaded_locations)
        self.map_window.destroy()
  



    def load_latest_location_file(self):
        downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
        base_name = "location"
        extension = ".json"

    # Match files like location.json, location (1).json, etc.
        pattern = re.compile(rf"{base_name}( \(\d+\))?{re.escape(extension)}$")
        location_files = [
            os.path.join(downloads_folder, f)
            for f in os.listdir(downloads_folder)
            if pattern.match(f)
    ]

        if not location_files:
           messagebox.showerror("Error", "No location files found in Downloads folder.", parent=self.map_window)
           return None

    # Get latest modified file
        latest_file = max(location_files, key=os.path.getmtime)

    # Load JSON
        with open(latest_file, "r") as f:
           locations = json.load(f)

    # Extract fields for each location
        for loc in locations:
           name = loc.get("name", "Unknown")
           lat = loc.get("lat", 0.0)
           lon = loc.get("lon", 0.0)
           delivery_type = loc.get("delivery_type", "unspecified").lower()

           print(f"Loaded: {name} - ({lat}, {lon}) - {delivery_type}")

        messagebox.showinfo("LOADING", f"Loading Total Cost and Redirecting you to Maps", parent=self.map_window)
        return locations



    def is_routable(self , client, location):
        try:
            coords = [location["lon"], location["lat"]]
            test_route = client.directions(
            coordinates=[coords, coords],  # same point to same point
            profile="driving-car",
        )
            return True
        except Exception as e:
            print(f"⚠️ Error validating {location['name']}: {e}")
            return False



    def get_ors_distance_matrix(self, locations, api_key):
        client = openrouteservice.Client(key=api_key)
        valid_locations = [loc for loc in locations if self.is_routable(client, loc)]

    # ORS requires coordinates in [lon, lat] format
        coords = [[loc["lon"], loc["lat"]] for loc in locations]

    # ✅ Validate coordinates before making the request
        for i, coord in enumerate(coords):
            if (
            not isinstance(coord, list)
            or len(coord) != 2
            or not isinstance(coord[0], (int, float))
            or not isinstance(coord[1], (int, float))
            ):
                print(f"❌ Invalid coordinate at index {i}: {coord}")
                return None

        try:
            print("📍 Sending coordinates to ORS:", coords)

            matrix = client.distance_matrix(
            locations=coords,
            profile='driving-car',  # other options: 'cycling-regular', 'foot-walking', etc.
            metrics=["distance", "duration"],
            resolve_locations=False,
            units="m"
             )

            return matrix

        except openrouteservice.exceptions.ApiError as api_error:
            print(f"❌ ORS API Error: {api_error.status_code} ({api_error})")
            return None

        except Exception as e:
            print(f"❌ ORS Unexpected Error: {e}")
            return None



    def build_cost_matrix_ors(self,matrix_data, n):
        distances = matrix_data.get("distances", [])
        durations = matrix_data.get("durations", [])

        cost_matrix = [[None]*n for _ in range(n)]

        for i in range(n):
            for j in range(n):
                distance = distances[i][j]
                duration = durations[i][j]

                if distance is None or duration is None:
                    cost_matrix[i][j] = {
                    "distance": float('inf'),
                    "duration": float('inf'),
                    "traffic_duration": float('inf')
                     }
                else:
                    cost_matrix[i][j] = {
                    "distance": distance,            # meters
                    "duration": duration,            # seconds
                    "traffic_duration": duration     # ORS does not provide real-time traffic
                     }

        return cost_matrix
    def compute_total_cost(self, route, cost_matrix, cost_type="duration"):
        total_cost = 0
        for i in range(1, len(route)):
           src = route[i - 1]
           dst = route[i]

           cost_data = cost_matrix[src][dst]
           if not cost_data or cost_type not in cost_data:
               print(f"⚠️ Missing or invalid cost data from {src} to {dst}, skipping.")
               continue

           total_cost += cost_data[cost_type]

        return total_cost


    def simulated_annealing_partial(self, cost_matrix, node_indices,locations,  start_idx=None, end_idx=None, cost_type="duration" ):
    # Allow fixing start or end if required
        internal = node_indices[:]
        if start_idx in internal:
            internal.remove(start_idx)
        if end_idx in internal:
            internal.remove(end_idx)

        random.shuffle(internal)

        route = []
        if start_idx is not None:
            route.append(start_idx)
        route += internal
        if end_idx is not None:
            route.append(end_idx)

        best_route = route[:]
        best_cost = self.compute_total_cost(best_route, cost_matrix, cost_type)

        T = 10000
        T_min = 1e-4
        alpha = 0.995

        while T > T_min:
            if len(route) <= 3:
                 break  # Not enough points to optimize between start and end

            try:
                 i, j = random.sample(range(1, len(route) - 1), 2)
            except ValueError:
                  break  # Prevents sampling error
            
            new_route = route[:]
            new_route[i], new_route[j] = new_route[j], new_route[i]

            current_cost = self.compute_total_cost(route, cost_matrix, cost_type)
            new_cost = self.compute_total_cost(new_route, cost_matrix, cost_type)

            if new_cost < current_cost or random.random() < math.exp((current_cost - new_cost) / T):
                route = new_route[:]
                if new_cost < best_cost:
                   best_route = new_route[:]
                   best_cost = new_cost

            T *= alpha

        optimized_coords = [[locations[i]["lon"], locations[i]["lat"]] for i in best_route]

# Get full route path from ORS
        route_geometry = self.get_ors_route_geometry(optimized_coords, api_key="5b3ce3597851110001cf62487cf95d8f3f7c40d1910f1f37323147f5")

        return best_route, best_cost


   

    def open_route_in_google_maps(self, optimized_route, locations):
    # ✅ Check that route and locations are valid
        if not optimized_route or not locations:
            print("❌ Missing route or locations.")
            return

    # ✅ Ensure it's a round trip like: [0, ..., 0]
        if optimized_route[0] != optimized_route[-1]:
            print("❌ Route is not a round trip (start != end)")
            return

    # ✅ Validate coordinates
        for idx in optimized_route:
            loc = locations[idx]
            if 'lat' not in loc or 'lon' not in loc:
                print(f"❌ Missing lat/lon at index {idx}")
                return
            if loc['lat'] is None or loc['lon'] is None:
                print(f"❌ Invalid coordinates at index {idx}: {loc}")
                return

    # ✅ Build Google Maps URL
        base_url = "https://www.google.com/maps/dir/?api=1"
        origin = f"{locations[optimized_route[0]]['lat']},{locations[optimized_route[0]]['lon']}"
        destination = origin  # round trip ends where it started

    # ✅ Waypoints between start and end
        waypoints = [
        f"{locations[i]['lat']},{locations[i]['lon']}"
        for i in optimized_route[1:-1]
        ]
        waypoint_str = "|".join(waypoints)

        full_url = f"{base_url}&origin={origin}&destination={destination}"
        if waypoint_str:
            full_url += f"&waypoints={waypoint_str}"
        full_url += "&travelmode=driving"

        print("🔗 Opening Google Maps Round Trip...")
        print(full_url)

        webbrowser.open(full_url)



    def split_deliveries_by_type(self, locations):
        fast = []
        slow = []

        for i, loc in enumerate(locations):
            if i == 0:
                continue  # index 0 is company
            if loc['delivery_type'].lower() == "fast":
                fast.append(i)
            else:
                slow.append(i)
        return fast, slow


    def optimize_with_time_windows(self, locations, cost_matrix ,cost_type ):
        fast, slow = self.split_deliveries_by_type(locations)

    # Optimize fast deliveries: from company (0) to last fast
        fast_route, _ = self.simulated_annealing_partial(
            cost_matrix=cost_matrix,
    node_indices=fast,
    locations=locations,
    start_idx=0,
    cost_type=cost_type
        )
        
        last_fast = fast_route[-1]

    # Optimize slow deliveries: from last fast to 0
        slow_route, _ = self.simulated_annealing_partial(
            cost_matrix, node_indices=slow,locations=locations, start_idx=last_fast, end_idx=0, cost_type=cost_type
        )

    # Combine final route
        full_route = fast_route + slow_route[1:]  # avoid repeating last_fast twice
        total_cost = self.compute_total_cost(full_route, cost_matrix, cost_type)

        return full_route , total_cost




          

    def get_ors_route_geometry(self, coords, api_key):
        import openrouteservice

        try:
        # Validate input coordinates
            if not coords or not isinstance(coords, list):
                print("❌ Coordinates input is missing or invalid format.")
                return None

            for i, coord in enumerate(coords):
                if not isinstance(coord, list) or len(coord) != 2 or None in coord:
                    print(f"❌ Invalid coordinate at index {i}: {coord}")
                    return None

            client = openrouteservice.Client(key=api_key)

        # Request ORS route
            response = client.directions(
            coordinates=coords,
            profile='driving-car',
            format='geojson',
            validate=True,
            instructions=False  # Skip turn-by-turn instructions
        )

            geometry = response['features'][0]['geometry']
            print("✅ ORS Route Geometry fetched successfully.")
            return geometry

        except openrouteservice.exceptions.ApiError as api_err:
            print(f"❌ ORS API Error: {api_err}")
        except openrouteservice.exceptions.HTTPError as http_err:
            print(f"❌ ORS HTTP Error: {http_err}")
        except Exception as e:
            print(f"❌ Unexpected ORS Error: {e}")

        return None



if __name__ == "__main__":
    app = App()
