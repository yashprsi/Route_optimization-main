import tkinter as tk
from PIL import Image, ImageTk
import webbrowser
import json
import math
import itertools
import os
from tkinter import messagebox

class App:
    def __init__(self):
        self.main_window = tk.Tk()
        self.main_window.geometry("1050x584")
        self.main_window.title("Logistics Optimization")

        original_img = Image.open(r"app1\app1\logistics_mixed_background_1773587016920.png")
        resized_img = original_img.resize((1050, 584), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized_img)
        self.bg_label = tk.Label(self.main_window, image=self.bg_image)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.selected_option = tk.StringVar()
        self.selected_option.set("COST")
        options = ["TIME", "COST"]
        self.dropdown_menu = tk.OptionMenu(self.main_window, self.selected_option, *options)
        self.dropdown_menu.place(x=89, y=350, width=300, height=30)

        self.login_button_main_button = tk.Button(


            self.main_window,
            text="SUBMIT",
            command=self.on_submit
        )
        self.login_button_main_button.place(x=85, y=450, width=320, height=50)

        self.main_window.mainloop()

    def on_submit(self):
        selected = self.selected_option.get()
        if selected == "TIME":
            self.time()
        elif selected == "COST":
            self.cost()

    def time(self):
        self.time_window = tk.Toplevel(self.main_window)
        self.time_window.geometry("1050x584")
        self.time_window.config(bg="black")

        self.bg_image_time = self.bg_image
        self.bg_label_time = tk.Label(self.time_window, image=self.bg_image_time)
        self.bg_label_time.grid(row=0, column=0, columnspan=2)

    def cost(self):
        self.cost_window = tk.Toplevel(self.main_window)
        self.cost_window.geometry("1050x584")
        self.cost_window.config(bg="black")

        self.bg_image_cost = self.bg_image
        self.bg_label_cost = tk.Label(self.cost_window, image=self.bg_image_cost)
        self.bg_label_cost.grid(row=0, column=0, columnspan=2)

        webbrowser.open(r"file:///C:/Users/Admin/OneDrive/Documents/Desktop/Route_optimization-main/HTMLPage1.html")

        def show_optimized_route():
            try:
                locations = self.load_locations(os.path.join(os.path.expanduser("~"), "Downloads"))

                if len(locations) != 5:
                     messagebox.showerror("Error", "You must provide exactly 5 locations.")
                     return

                route, cost = self.find_best_route(locations)

        
                route_str = "\n".join([f"Location {i+1}: {lat}, {lng}" for i, (lat, lng) in enumerate(route)])

        
                maps_base = "https://www.google.com/maps/dir/"
                maps_route = "/".join([f"{lat},{lng}" for lat, lng in route])
                maps_url = maps_base + maps_route

        
                messagebox.showinfo("Optimized Route",
                            f"Total Cost: {cost:.2f} km\n\nRoute:\n{route_str}\n\nOpening route in Google Maps...")

        
                webbrowser.open(maps_url)

            except Exception as e:
                 messagebox.showerror("ERROR", str(e))

        self.submit_btn = tk.Button(self.cost_window, text="Load Route & Optimize", command=show_optimized_route)
        self.submit_btn.place(x=400, y=500, width=250, height=40)


    def haversine(self, coord1, coord2):
        R = 6371  # km
        lat1, lon1 = coord1
        lat2, lon2 = coord2
        phi1, phi2 = math.radians(lat1), math.radians(lat2)
        dphi = math.radians(lat2 - lat1)
        dlambda = math.radians(lon2 - lon1)
        a = math.sin(dphi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2)**2
        return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    def load_locations(self, folder_path=None):
        if folder_path is None:
            folder_path = os.path.join(os.path.expanduser("~"), "Downloads")
    
        json_files = [f for f in os.listdir(folder_path) if f.endswith(".json")]

        if not json_files:
            raise FileNotFoundError("No JSON files found in the Downloads folder.")

    
        full_paths = [os.path.join(folder_path, f) for f in json_files]

   
        latest_file = max(full_paths, key=os.path.getmtime)

        with open(latest_file, "r") as f:
            data = json.load(f)

        return [(loc["lat"], loc["lng"]) for loc in data]

    def find_best_route(self, locations):
        start = locations[0]
        deliveries = locations[1:]
        best_route = None
        min_cost = float("inf")

        for perm in itertools.permutations(deliveries):
            route = [start] + list(perm) + [start]
            cost = sum(self.haversine(route[i], route[i + 1]) for i in range(len(route) - 1))
            if cost < min_cost:
                min_cost = cost
                best_route = route

        return best_route, min_cost


if __name__ == "__main__":
    app = App()
