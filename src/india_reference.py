"""Nationwide reference profiles used by the synthetic academic demo.

The entries provide representative state/UT, crop, season, soil, and climate
coverage for the dashboard. They are not official agricultural statistics.
"""

from __future__ import annotations

import pandas as pd


STATE_PROFILES: dict[str, dict[str, object]] = {
    "Andhra Pradesh": {"type": "State", "capital": "Amaravati", "lat": 16.5062, "lon": 80.6480, "districts": ["Guntur", "Kurnool", "Visakhapatnam"], "zone": "Coastal & semi-arid", "soils": ["Red", "Black", "Alluvial"], "crops": ["Rice", "Maize", "Groundnut", "Cotton", "Sugarcane", "Chilli", "Tobacco"], "rainfall": 940, "temperature": 28.0},
    "Arunachal Pradesh": {"type": "State", "capital": "Itanagar", "lat": 27.0844, "lon": 93.6053, "districts": ["Papum Pare", "Tawang", "East Siang"], "zone": "Eastern Himalayan", "soils": ["Mountain", "Red", "Loamy"], "crops": ["Rice", "Maize", "Finger Millet", "Orange", "Ginger", "Potato"], "rainfall": 2780, "temperature": 19.0},
    "Assam": {"type": "State", "capital": "Dispur", "lat": 26.1433, "lon": 91.7898, "districts": ["Kamrup", "Dibrugarh", "Jorhat"], "zone": "Brahmaputra valley", "soils": ["Alluvial", "Loamy", "Clay"], "crops": ["Rice", "Tea", "Jute", "Mustard", "Potato", "Sugarcane"], "rainfall": 2250, "temperature": 25.0},
    "Bihar": {"type": "State", "capital": "Patna", "lat": 25.5941, "lon": 85.1376, "districts": ["West Champaran", "Patna", "Muzaffarpur"], "zone": "Middle Gangetic plain", "soils": ["Alluvial", "Loamy", "Clay"], "crops": ["Rice", "Wheat", "Maize", "Sugarcane", "Lentil", "Potato"], "rainfall": 1180, "temperature": 26.0},
    "Chhattisgarh": {"type": "State", "capital": "Raipur", "lat": 21.2514, "lon": 81.6296, "districts": ["Raipur", "Durg", "Bastar"], "zone": "Eastern plateau", "soils": ["Red", "Laterite", "Loamy"], "crops": ["Rice", "Maize", "Chickpea", "Soybean", "Pigeon Pea", "Groundnut"], "rainfall": 1290, "temperature": 26.5},
    "Goa": {"type": "State", "capital": "Panaji", "lat": 15.4909, "lon": 73.8278, "districts": ["North Goa", "South Goa", "Ponda"], "zone": "West coast", "soils": ["Laterite", "Sandy", "Alluvial"], "crops": ["Rice", "Coconut", "Cashew", "Arecanut", "Banana", "Mango"], "rainfall": 3000, "temperature": 27.0},
    "Gujarat": {"type": "State", "capital": "Gandhinagar", "lat": 23.2156, "lon": 72.6369, "districts": ["Ahmedabad", "Rajkot", "Surat"], "zone": "Western dry & coastal", "soils": ["Black", "Alluvial", "Saline"], "crops": ["Cotton", "Groundnut", "Wheat", "Pearl Millet", "Sugarcane", "Mustard"], "rainfall": 800, "temperature": 27.5},
    "Haryana": {"type": "State", "capital": "Chandigarh", "lat": 30.7333, "lon": 76.7794, "districts": ["Hisar", "Karnal", "Rohtak"], "zone": "Trans-Gangetic plain", "soils": ["Alluvial", "Loamy", "Sandy"], "crops": ["Wheat", "Rice", "Mustard", "Cotton", "Sugarcane", "Pearl Millet"], "rainfall": 620, "temperature": 25.0},
    "Himachal Pradesh": {"type": "State", "capital": "Shimla", "lat": 31.1048, "lon": 77.1734, "districts": ["Shimla", "Kangra", "Mandi"], "zone": "Western Himalayan", "soils": ["Mountain", "Loamy", "Sandy"], "crops": ["Apple", "Maize", "Wheat", "Potato", "Ginger", "Peas"], "rainfall": 1250, "temperature": 16.0},
    "Jharkhand": {"type": "State", "capital": "Ranchi", "lat": 23.3441, "lon": 85.3096, "districts": ["Ranchi", "Dhanbad", "East Singhbhum"], "zone": "Chota Nagpur plateau", "soils": ["Red", "Laterite", "Loamy"], "crops": ["Rice", "Maize", "Pigeon Pea", "Mustard", "Potato", "Finger Millet"], "rainfall": 1340, "temperature": 24.5},
    "Karnataka": {"type": "State", "capital": "Bengaluru", "lat": 12.9716, "lon": 77.5946, "districts": ["Mysuru", "Belagavi", "Dharwad"], "zone": "Deccan plateau & coast", "soils": ["Black", "Red", "Laterite"], "crops": ["Finger Millet", "Coffee", "Sugarcane", "Maize", "Groundnut", "Cotton", "Arecanut"], "rainfall": 1240, "temperature": 24.0},
    "Kerala": {"type": "State", "capital": "Thiruvananthapuram", "lat": 8.5241, "lon": 76.9366, "districts": ["Wayanad", "Idukki", "Palakkad"], "zone": "Humid west coast", "soils": ["Laterite", "Alluvial", "Peaty"], "crops": ["Coconut", "Rubber", "Banana", "Rice", "Black Pepper", "Cardamom", "Coffee"], "rainfall": 2920, "temperature": 27.0},
    "Madhya Pradesh": {"type": "State", "capital": "Bhopal", "lat": 23.2599, "lon": 77.4126, "districts": ["Indore", "Bhopal", "Jabalpur"], "zone": "Central plateau", "soils": ["Black", "Red", "Alluvial"], "crops": ["Wheat", "Soybean", "Chickpea", "Mustard", "Maize", "Cotton"], "rainfall": 1160, "temperature": 25.5},
    "Maharashtra": {"type": "State", "capital": "Mumbai", "lat": 19.0760, "lon": 72.8777, "districts": ["Nashik", "Pune", "Nagpur"], "zone": "Western plateau & coast", "soils": ["Black", "Laterite", "Red"], "crops": ["Cotton", "Soybean", "Sugarcane", "Sorghum", "Onion", "Orange"], "rainfall": 1120, "temperature": 26.0},
    "Manipur": {"type": "State", "capital": "Imphal", "lat": 24.8170, "lon": 93.9368, "districts": ["Imphal West", "Thoubal", "Churachandpur"], "zone": "North-eastern hills", "soils": ["Mountain", "Red", "Loamy"], "crops": ["Rice", "Maize", "Pineapple", "Ginger", "Potato", "Black Gram"], "rainfall": 1470, "temperature": 21.0},
    "Meghalaya": {"type": "State", "capital": "Shillong", "lat": 25.5788, "lon": 91.8933, "districts": ["East Khasi Hills", "West Garo Hills", "Ri Bhoi"], "zone": "North-eastern hills", "soils": ["Laterite", "Mountain", "Loamy"], "crops": ["Rice", "Maize", "Potato", "Pineapple", "Ginger", "Turmeric"], "rainfall": 2810, "temperature": 18.0},
    "Mizoram": {"type": "State", "capital": "Aizawl", "lat": 23.7271, "lon": 92.7176, "districts": ["Aizawl", "Lunglei", "Champhai"], "zone": "North-eastern hills", "soils": ["Red", "Laterite", "Mountain"], "crops": ["Rice", "Maize", "Ginger", "Turmeric", "Orange", "Banana"], "rainfall": 2160, "temperature": 21.5},
    "Nagaland": {"type": "State", "capital": "Kohima", "lat": 25.6751, "lon": 94.1086, "districts": ["Kohima", "Dimapur", "Mokokchung"], "zone": "North-eastern hills", "soils": ["Mountain", "Red", "Loamy"], "crops": ["Rice", "Maize", "Finger Millet", "Potato", "Ginger", "Pineapple"], "rainfall": 1800, "temperature": 20.5},
    "Odisha": {"type": "State", "capital": "Bhubaneswar", "lat": 20.2961, "lon": 85.8245, "districts": ["Cuttack", "Ganjam", "Sambalpur"], "zone": "Eastern coastal plain", "soils": ["Red", "Laterite", "Alluvial"], "crops": ["Rice", "Groundnut", "Green Gram", "Black Gram", "Jute", "Sugarcane"], "rainfall": 1450, "temperature": 27.0},
    "Punjab": {"type": "State", "capital": "Chandigarh", "lat": 30.7333, "lon": 76.7794, "districts": ["Ludhiana", "Amritsar", "Patiala"], "zone": "Trans-Gangetic plain", "soils": ["Alluvial", "Loamy", "Sandy"], "crops": ["Wheat", "Rice", "Cotton", "Maize", "Sugarcane", "Potato"], "rainfall": 650, "temperature": 24.5},
    "Rajasthan": {"type": "State", "capital": "Jaipur", "lat": 26.9124, "lon": 75.7873, "districts": ["Jaipur", "Kota", "Udaipur"], "zone": "Western arid", "soils": ["Desert", "Sandy", "Alluvial"], "crops": ["Wheat", "Pearl Millet", "Mustard", "Chickpea", "Barley", "Cotton"], "rainfall": 570, "temperature": 27.0},
    "Sikkim": {"type": "State", "capital": "Gangtok", "lat": 27.3389, "lon": 88.6065, "districts": ["Gangtok", "Namchi", "Gyalshing"], "zone": "Eastern Himalayan", "soils": ["Mountain", "Loamy", "Red"], "crops": ["Maize", "Rice", "Cardamom", "Ginger", "Potato", "Orange"], "rainfall": 2730, "temperature": 15.5},
    "Tamil Nadu": {"type": "State", "capital": "Chennai", "lat": 13.0827, "lon": 80.2707, "districts": ["Coimbatore", "Thanjavur", "Madurai"], "zone": "Southern plateau & coast", "soils": ["Red", "Black", "Alluvial"], "crops": ["Rice", "Sugarcane", "Cotton", "Groundnut", "Banana", "Coconut"], "rainfall": 950, "temperature": 28.0},
    "Telangana": {"type": "State", "capital": "Hyderabad", "lat": 17.3850, "lon": 78.4867, "districts": ["Warangal", "Nizamabad", "Karimnagar"], "zone": "Deccan plateau", "soils": ["Black", "Red", "Loamy"], "crops": ["Rice", "Cotton", "Maize", "Pigeon Pea", "Chilli", "Groundnut"], "rainfall": 910, "temperature": 27.0},
    "Tripura": {"type": "State", "capital": "Agartala", "lat": 23.8315, "lon": 91.2868, "districts": ["West Tripura", "Dhalai", "Gomati"], "zone": "North-eastern hills", "soils": ["Red", "Laterite", "Alluvial"], "crops": ["Rice", "Rubber", "Tea", "Pineapple", "Potato", "Jute"], "rainfall": 2200, "temperature": 25.0},
    "Uttar Pradesh": {"type": "State", "capital": "Lucknow", "lat": 26.8467, "lon": 80.9462, "districts": ["Lucknow", "Varanasi", "Meerut"], "zone": "Upper & middle Gangetic plain", "soils": ["Alluvial", "Loamy", "Clay"], "crops": ["Wheat", "Rice", "Sugarcane", "Potato", "Mustard", "Peas"], "rainfall": 990, "temperature": 25.5},
    "Uttarakhand": {"type": "State", "capital": "Dehradun", "lat": 30.3165, "lon": 78.0322, "districts": ["Dehradun", "Nainital", "Haridwar"], "zone": "Western Himalayan & Terai", "soils": ["Mountain", "Alluvial", "Loamy"], "crops": ["Rice", "Wheat", "Finger Millet", "Apple", "Potato", "Sugarcane"], "rainfall": 1550, "temperature": 19.0},
    "West Bengal": {"type": "State", "capital": "Kolkata", "lat": 22.5726, "lon": 88.3639, "districts": ["Bardhaman", "Nadia", "Darjeeling"], "zone": "Lower Gangetic plain & hills", "soils": ["Alluvial", "Clay", "Mountain"], "crops": ["Rice", "Jute", "Potato", "Tea", "Mustard", "Pineapple"], "rainfall": 1750, "temperature": 26.0},
    "Andaman and Nicobar Islands": {"type": "Union Territory", "capital": "Port Blair", "lat": 11.6234, "lon": 92.7265, "districts": ["South Andaman", "North and Middle Andaman", "Nicobar"], "zone": "Humid island", "soils": ["Laterite", "Sandy", "Alluvial"], "crops": ["Rice", "Coconut", "Arecanut", "Banana", "Black Pepper", "Pineapple"], "rainfall": 3050, "temperature": 27.0},
    "Chandigarh": {"type": "Union Territory", "capital": "Chandigarh", "lat": 30.7333, "lon": 76.7794, "districts": ["Chandigarh", "Manimajra", "Burail"], "zone": "Trans-Gangetic urban fringe", "soils": ["Alluvial", "Loamy", "Sandy"], "crops": ["Wheat", "Rice", "Maize", "Mustard", "Potato", "Peas"], "rainfall": 1060, "temperature": 24.0},
    "Dadra and Nagar Haveli and Daman and Diu": {"type": "Union Territory", "capital": "Daman", "lat": 20.3974, "lon": 72.8328, "districts": ["Daman", "Diu", "Silvassa"], "zone": "Western coastal", "soils": ["Black", "Laterite", "Alluvial"], "crops": ["Rice", "Finger Millet", "Groundnut", "Mango", "Banana", "Sugarcane"], "rainfall": 1960, "temperature": 27.0},
    "Delhi": {"type": "Union Territory", "capital": "New Delhi", "lat": 28.6139, "lon": 77.2090, "districts": ["New Delhi", "North West Delhi", "South West Delhi"], "zone": "Trans-Gangetic urban fringe", "soils": ["Alluvial", "Loamy", "Sandy"], "crops": ["Wheat", "Mustard", "Pearl Millet", "Tomato", "Peas", "Maize"], "rainfall": 760, "temperature": 25.5},
    "Jammu and Kashmir": {"type": "Union Territory", "capital": "Srinagar", "lat": 34.0837, "lon": 74.7973, "districts": ["Srinagar", "Jammu", "Anantnag"], "zone": "Western Himalayan valleys", "soils": ["Mountain", "Loamy", "Alluvial"], "crops": ["Apple", "Rice", "Wheat", "Maize", "Saffron", "Mustard"], "rainfall": 1010, "temperature": 13.5},
    "Ladakh": {"type": "Union Territory", "capital": "Leh", "lat": 34.1526, "lon": 77.5771, "districts": ["Leh", "Kargil", "Nubra"], "zone": "Cold arid Himalayan", "soils": ["Mountain", "Sandy", "Loamy"], "crops": ["Barley", "Wheat", "Peas", "Apple", "Potato", "Mustard"], "rainfall": 110, "temperature": 7.0},
    "Lakshadweep": {"type": "Union Territory", "capital": "Kavaratti", "lat": 10.5667, "lon": 72.6417, "districts": ["Kavaratti", "Agatti", "Minicoy"], "zone": "Humid coral island", "soils": ["Sandy", "Saline", "Peaty"], "crops": ["Coconut", "Banana", "Tapioca", "Cucumber", "Watermelon", "Arecanut"], "rainfall": 1610, "temperature": 28.0},
    "Puducherry": {"type": "Union Territory", "capital": "Puducherry", "lat": 11.9416, "lon": 79.8083, "districts": ["Puducherry", "Karaikal", "Yanam"], "zone": "Southern coastal", "soils": ["Alluvial", "Red", "Sandy"], "crops": ["Rice", "Sugarcane", "Groundnut", "Coconut", "Banana", "Cotton"], "rainfall": 1250, "temperature": 28.0},
}


def _crop(group: str, base: float, rain: int, temp: float, seasons: list[str], soils: list[str], water: str) -> dict[str, object]:
    return {"group": group, "base_yield": base, "rain_opt": rain, "temp_opt": temp, "seasons": seasons, "soils": soils, "water_need": water}


CROP_PROFILES: dict[str, dict[str, object]] = {
    "Rice": _crop("Cereal", 3.8, 1250, 27, ["Kharif", "Rabi"], ["Alluvial", "Clay", "Loamy"], "High"),
    "Wheat": _crop("Cereal", 3.5, 650, 21, ["Rabi"], ["Alluvial", "Loamy", "Clay"], "Medium"),
    "Maize": _crop("Cereal", 3.2, 800, 25, ["Kharif", "Rabi", "Zaid"], ["Loamy", "Alluvial", "Black", "Red"], "Medium"),
    "Barley": _crop("Cereal", 2.8, 450, 18, ["Rabi"], ["Loamy", "Alluvial", "Sandy", "Mountain"], "Low"),
    "Pearl Millet": _crop("Millet", 2.0, 420, 28, ["Kharif"], ["Sandy", "Desert", "Loamy"], "Low"),
    "Finger Millet": _crop("Millet", 1.8, 750, 24, ["Kharif"], ["Red", "Laterite", "Mountain", "Loamy"], "Low"),
    "Sorghum": _crop("Millet", 2.2, 550, 27, ["Kharif", "Rabi"], ["Black", "Red", "Loamy"], "Low"),
    "Chickpea": _crop("Pulse", 1.5, 480, 21, ["Rabi"], ["Loamy", "Black", "Alluvial"], "Low"),
    "Lentil": _crop("Pulse", 1.25, 420, 19, ["Rabi"], ["Loamy", "Alluvial", "Clay"], "Low"),
    "Pigeon Pea": _crop("Pulse", 1.35, 700, 26, ["Kharif"], ["Loamy", "Black", "Red"], "Low"),
    "Black Gram": _crop("Pulse", 0.9, 700, 27, ["Kharif", "Zaid"], ["Loamy", "Black", "Alluvial"], "Low"),
    "Green Gram": _crop("Pulse", 0.85, 650, 27, ["Kharif", "Zaid"], ["Loamy", "Alluvial", "Red"], "Low"),
    "Mustard": _crop("Oilseed", 1.6, 500, 20, ["Rabi"], ["Alluvial", "Loamy", "Sandy"], "Low"),
    "Groundnut": _crop("Oilseed", 2.1, 750, 26, ["Kharif", "Zaid"], ["Sandy", "Loamy", "Red", "Black"], "Medium"),
    "Soybean": _crop("Oilseed", 1.8, 900, 25, ["Kharif"], ["Black", "Loamy", "Red"], "Medium"),
    "Sunflower": _crop("Oilseed", 1.6, 600, 25, ["Kharif", "Rabi", "Zaid"], ["Black", "Loamy", "Alluvial"], "Low"),
    "Sesame": _crop("Oilseed", 0.75, 550, 27, ["Kharif", "Zaid"], ["Sandy", "Loamy", "Red"], "Low"),
    "Sugarcane": _crop("Cash crop", 71.0, 1350, 28, ["Whole Year"], ["Alluvial", "Loamy", "Black"], "High"),
    "Cotton": _crop("Fibre", 1.9, 850, 27, ["Kharif"], ["Black", "Alluvial", "Red"], "Medium"),
    "Jute": _crop("Fibre", 2.5, 1600, 27, ["Kharif"], ["Alluvial", "Clay", "Loamy"], "High"),
    "Tobacco": _crop("Cash crop", 1.8, 650, 24, ["Rabi", "Whole Year"], ["Sandy", "Loamy", "Black"], "Medium"),
    "Tea": _crop("Plantation", 2.2, 2000, 21, ["Perennial"], ["Laterite", "Mountain", "Loamy"], "High"),
    "Coffee": _crop("Plantation", 1.05, 1800, 21, ["Perennial"], ["Laterite", "Mountain", "Loamy"], "High"),
    "Rubber": _crop("Plantation", 1.65, 2200, 27, ["Perennial"], ["Laterite", "Loamy", "Red"], "High"),
    "Coconut": _crop("Plantation", 9.0, 1800, 27, ["Perennial"], ["Sandy", "Laterite", "Alluvial"], "High"),
    "Arecanut": _crop("Plantation", 2.0, 2000, 26, ["Perennial"], ["Laterite", "Loamy", "Alluvial"], "High"),
    "Black Pepper": _crop("Spice", 0.8, 2000, 25, ["Perennial"], ["Laterite", "Loamy", "Mountain"], "High"),
    "Cardamom": _crop("Spice", 0.25, 2200, 20, ["Perennial"], ["Mountain", "Laterite", "Loamy"], "High"),
    "Saffron": _crop("Spice", 0.005, 450, 14, ["Rabi"], ["Mountain", "Loamy", "Sandy"], "Low"),
    "Chilli": _crop("Spice", 2.2, 800, 25, ["Kharif", "Rabi"], ["Black", "Red", "Loamy"], "Medium"),
    "Turmeric": _crop("Spice", 5.5, 1500, 26, ["Kharif"], ["Loamy", "Red", "Laterite"], "High"),
    "Ginger": _crop("Spice", 11.0, 1500, 24, ["Kharif"], ["Loamy", "Laterite", "Mountain"], "High"),
    "Potato": _crop("Vegetable", 24.0, 650, 19, ["Rabi", "Zaid"], ["Loamy", "Alluvial", "Mountain"], "Medium"),
    "Tomato": _crop("Vegetable", 28.0, 650, 23, ["Kharif", "Rabi", "Zaid"], ["Loamy", "Alluvial", "Red"], "Medium"),
    "Onion": _crop("Vegetable", 18.0, 600, 22, ["Kharif", "Rabi", "Zaid"], ["Loamy", "Alluvial", "Black"], "Medium"),
    "Peas": _crop("Vegetable", 6.0, 500, 18, ["Rabi"], ["Loamy", "Alluvial", "Mountain"], "Medium"),
    "Cucumber": _crop("Vegetable", 15.0, 500, 27, ["Zaid", "Kharif"], ["Sandy", "Loamy", "Alluvial"], "Medium"),
    "Watermelon": _crop("Fruit", 25.0, 450, 29, ["Zaid"], ["Sandy", "Loamy", "Alluvial"], "Medium"),
    "Banana": _crop("Fruit", 32.0, 1700, 27, ["Whole Year", "Perennial"], ["Loamy", "Alluvial", "Laterite"], "High"),
    "Mango": _crop("Fruit", 10.0, 900, 27, ["Perennial"], ["Loamy", "Alluvial", "Red", "Laterite"], "Medium"),
    "Apple": _crop("Fruit", 8.0, 1000, 15, ["Perennial"], ["Mountain", "Loamy", "Sandy"], "Medium"),
    "Orange": _crop("Fruit", 12.0, 1100, 24, ["Perennial"], ["Loamy", "Red", "Laterite"], "Medium"),
    "Pineapple": _crop("Fruit", 40.0, 1800, 25, ["Perennial"], ["Laterite", "Loamy", "Red"], "High"),
    "Cashew": _crop("Nut", 0.9, 1200, 27, ["Perennial"], ["Laterite", "Sandy", "Red"], "Low"),
    "Tapioca": _crop("Tuber", 25.0, 1200, 26, ["Whole Year"], ["Laterite", "Red", "Sandy"], "Medium"),
}


SOIL_PROFILES: dict[str, dict[str, str]] = {
    "Alluvial": {"texture": "Silt to loam", "strength": "Fertile and versatile", "focus": "Rice, wheat, sugarcane, vegetables"},
    "Black": {"texture": "Clay-rich", "strength": "High moisture retention", "focus": "Cotton, soybean, sorghum, pulses"},
    "Red": {"texture": "Sandy to loamy", "strength": "Well drained", "focus": "Millets, groundnut, pulses, horticulture"},
    "Laterite": {"texture": "Porous and acidic", "strength": "Suited to high-rainfall crops with management", "focus": "Tea, coffee, rubber, cashew"},
    "Sandy": {"texture": "Coarse and free draining", "strength": "Easy root growth", "focus": "Groundnut, watermelon, millet, coconut"},
    "Loamy": {"texture": "Balanced sand-silt-clay", "strength": "Balanced drainage and nutrients", "focus": "Maize, vegetables, pulses, fruit"},
    "Clay": {"texture": "Fine and dense", "strength": "Strong water retention", "focus": "Rice, jute, selected cereals"},
    "Mountain": {"texture": "Shallow to forest loam", "strength": "Cool-climate potential", "focus": "Apple, tea, barley, potato, spices"},
    "Desert": {"texture": "Arid and sandy", "strength": "Drought-tolerant systems", "focus": "Pearl millet, barley, mustard, pulses"},
    "Saline": {"texture": "Salt affected", "strength": "Requires reclamation and tolerant varieties", "focus": "Selected barley, mustard, cotton"},
    "Peaty": {"texture": "Organic and moisture rich", "strength": "High organic matter", "focus": "Rice, coconut, selected vegetables"},
}


CROP_HINDI_NAMES: dict[str, str] = {
    "Rice": "धान",
    "Wheat": "गेहूँ",
    "Maize": "मक्का",
    "Barley": "जौ",
    "Pearl Millet": "बाजरा",
    "Finger Millet": "रागी / मंडुआ",
    "Sorghum": "ज्वार",
    "Chickpea": "चना",
    "Lentil": "मसूर",
    "Pigeon Pea": "अरहर / तूर",
    "Black Gram": "उड़द",
    "Green Gram": "मूंग",
    "Mustard": "सरसों",
    "Groundnut": "मूंगफली",
    "Soybean": "सोयाबीन",
    "Sunflower": "सूरजमुखी",
    "Sesame": "तिल",
    "Sugarcane": "गन्ना",
    "Cotton": "कपास",
    "Jute": "जूट / पटसन",
    "Tobacco": "तंबाकू",
    "Tea": "चाय",
    "Coffee": "कॉफी",
    "Rubber": "रबर",
    "Coconut": "नारियल",
    "Arecanut": "सुपारी",
    "Black Pepper": "काली मिर्च",
    "Cardamom": "इलायची",
    "Saffron": "केसर",
    "Chilli": "मिर्च",
    "Turmeric": "हल्दी",
    "Ginger": "अदरक",
    "Potato": "आलू",
    "Tomato": "टमाटर",
    "Onion": "प्याज",
    "Peas": "मटर",
    "Cucumber": "खीरा",
    "Watermelon": "तरबूज",
    "Banana": "केला",
    "Mango": "आम",
    "Apple": "सेब",
    "Orange": "संतरा",
    "Pineapple": "अनानास",
    "Cashew": "काजू",
    "Tapioca": "कसावा / टैपिओका",
}


SOIL_HINDI_NAMES: dict[str, str] = {
    "Alluvial": "जलोढ़ मिट्टी",
    "Black": "काली मिट्टी",
    "Red": "लाल मिट्टी",
    "Laterite": "लैटेराइट मिट्टी",
    "Sandy": "रेतीली मिट्टी",
    "Loamy": "दोमट मिट्टी",
    "Clay": "चिकनी मिट्टी",
    "Mountain": "पर्वतीय मिट्टी",
    "Desert": "मरुस्थलीय मिट्टी",
    "Saline": "लवणीय मिट्टी",
    "Peaty": "पीटयुक्त मिट्टी",
}


def crop_display_name(crop: str) -> str:
    """Return a consistent English–Hindi crop label for selectors and cards."""
    hindi = CROP_HINDI_NAMES.get(crop, "")
    return f"{crop} · {hindi}" if hindi else crop


def soil_display_name(soil: str) -> str:
    """Return a consistent English–Hindi soil label for selectors and cards."""
    hindi = SOIL_HINDI_NAMES.get(soil, "")
    return f"{soil} · {hindi}" if hindi else soil


def crop_image_slug(crop: str) -> str:
    return crop.lower().replace(" ", "-")


def state_catalog_dataframe() -> pd.DataFrame:
    rows = []
    for state, profile in STATE_PROFILES.items():
        rows.append({
            "state": state,
            "administrative_type": profile["type"],
            "capital": profile["capital"],
            "latitude": profile["lat"],
            "longitude": profile["lon"],
            "agro_climate_zone": profile["zone"],
            "representative_districts": " | ".join(profile["districts"]),
            "dominant_soils": " | ".join(profile["soils"]),
            "dominant_soils_bilingual": " | ".join(soil_display_name(soil) for soil in profile["soils"]),
            "major_crops": " | ".join(profile["crops"]),
            "major_crops_bilingual": " | ".join(crop_display_name(crop) for crop in profile["crops"]),
            "reference_annual_rainfall_mm": profile["rainfall"],
            "reference_mean_temperature_c": profile["temperature"],
        })
    return pd.DataFrame(rows).sort_values("state").reset_index(drop=True)


def crop_catalog_dataframe() -> pd.DataFrame:
    rows = []
    for crop, profile in CROP_PROFILES.items():
        rows.append({
            "crop": crop,
            "crop_hindi": CROP_HINDI_NAMES[crop],
            "crop_name_bilingual": crop_display_name(crop),
            "crop_group": profile["group"],
            "typical_seasons": " | ".join(profile["seasons"]),
            "suitable_soils": " | ".join(profile["soils"]),
            "reference_yield_t_ha": profile["base_yield"],
            "optimum_rainfall_mm": profile["rain_opt"],
            "optimum_temperature_c": profile["temp_opt"],
            "water_need": profile["water_need"],
            "image_file": f"assets/images/crops/{crop_image_slug(crop)}.webp",
        })
    return pd.DataFrame(rows).sort_values(["crop_group", "crop"]).reset_index(drop=True)


def soil_catalog_dataframe() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "soil_type": soil,
                "soil_type_hindi": SOIL_HINDI_NAMES[soil],
                "soil_name_bilingual": soil_display_name(soil),
                **profile,
            }
            for soil, profile in SOIL_PROFILES.items()
        ]
    )
