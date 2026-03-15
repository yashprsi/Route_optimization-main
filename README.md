
# 🚚 Logistics Route Optimization Suite

This repository provides a desktop GUI toolkit for logistics, delivery routing, and route optimization. Built with Python (`tkinter`), OpenRouteService API, and interactive map views, it helps you plan, analyze, and visualize optimal delivery routes.

---

## 📦 Project Structure

- **Main UI:** [`app1/app1/app1.py`](app1/app1/app1.py)
	- Input inventory/delivery data
	- Parse dimensions and weight constraints
	- Select ideal vehicle from a fleet
	- Plan delivery paths using OpenStreetMap and OpenRouteService
	- Save results and view load metrics

- **Route Analyzer:** [`optimized_route/optimized_route/optimized_route.py`](optimized_route/optimized_route/optimized_route.py)
	- Visualize optimal routes on a map
	- Analyze cost/time using the Haversine formula and route permutations

---

## 🛠️ Prerequisites

- Python 3.x
- The following Python packages:
	- `tkintermapview`
	- `openrouteservice`
	- `polyline`
	- `pandas`
	- `requests`
	- `Pillow` (for image scaling)

### Install Dependencies

```bash
pip install tkintermapview openrouteservice polyline pandas requests Pillow
```

---

## 🚀 Usage

Run these commands from the project root:

### Start the Main Logistics Suite

```bash
python app1/app1/app1.py
```

### Start the Cost/Time Route Analyzer

```bash
python optimized_route/optimized_route/optimized_route.py
```

---

## ⚙️ Additional Notes

- **Background Images:**
	- Both tools resize background images dynamically. If distributing, place image assets in an `assets/` folder.
- **OpenRouteService:**
	- The main UI uses an ORS developer API key for route matrix building.
- **Downloads Folder:**
	- By default, JSON location imports are loaded from your user `Downloads` directory.

---

## 📝 License

This project is provided for educational and demonstration purposes. Please review and update API keys and image assets before public distribution.
