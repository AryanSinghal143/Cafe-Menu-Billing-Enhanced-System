# Aryan's Cafe Menu & Billing System — Enhanced

A Python console app to take orders, apply discounts, add GST, and generate a neat bill. Bills are saved to files and a **persistent sales log** is kept for reporting.

## ✨ Features
- Categorized menu with recommendations
- Multiple items & quantities
- **Discounts**: percentage or flat
- **GST** calculation (default 18%)
- **Saves bills** as text files in `./bills`
- **Sales log** appended to `sales.csv`

## 🚀 Run
```bash
python main.py
```
Then follow the prompts.

## 🗂 Project Structure
```
cafe-menu-billing-enhanced/
├─ main.py
├─ README.md
├─ .gitignore
├─ requirements.txt
├─ bills/
│  └─ .gitkeep
└─ sales.csv   # created after first run
```

## 🧾 Output
- Bill text files in `./bills/bill_YYYYMMDD_HHMMSS.txt`
- Sales CSV row appended per bill

## 🛠 Requirements
- Python 3.8+ (no external packages required)

## 📄 License
MIT
