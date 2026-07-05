# Construction Site Tracker

A simple **Python-based Construction Site Management System** that helps track site progress, budget, contractors, and project photos through an easy-to-use Command Line Interface (CLI).

This project stores all information locally using a JSON database, making it lightweight and easy to run without external dependencies.

---

## Features

-  Upload and record construction site photos
-  Add daily/weekly progress reports
-  Track project income and expenses
-  Manage contractor information
-  View a project dashboard with:
  - Budget summary
  - Recent photos
  - Recent reports
  - Contractor list
-  Automatic data storage using JSON

---

## Project Structure

```
construction-site-tracker/
│
├── main.py              # Main application
├── site_data.json       # Local data storage (auto-generated)
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.8 or higher

Check your version:

```bash
python --version
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/construction-site-tracker.git
```

Navigate to the project folder:

```bash
cd construction-site-tracker
```

Run the program:

```bash
python main.py
```

---

## Main Menu

```
CONSTRUCTION TRACKING SYSTEM

1. View Dashboard
2. Upload Photo
3. Add Progress Report
4. Add Budget Entry
5. Add Contractor
6. Exit
```

---

## Dashboard

The dashboard displays:

- Total Income
- Total Expenses
- Current Balance
- Latest Uploaded Photos
- Recent Progress Reports
- Contractor Details

---

## Data Storage

All project information is stored locally in:

```
site_data.json
```

The application automatically creates this file when it is first run.

Example structure:

```json
{
    "photos": [],
    "reports": [],
    "budgets": [],
    "contractors": []
}
```

---

## Technologies Used

- Python
- JSON
- os module
- datetime module

---

## Future Improvements

- Add user authentication
- Search and filter reports
- Edit/Delete records
- Export reports to PDF
- Upload actual image files instead of storing paths
- SQLite or MySQL database support
- GUI using Tkinter or PyQt
- Web version using Flask or Django
- Charts for budget analysis
- Multiple project support

---

## Learning Objectives

This project demonstrates:

- File handling
- JSON data management
- CRUD operations
- Menu-driven CLI applications
- Modular Python programming
- Budget calculations
- Data persistence

---

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## License

This project is licensed under the MIT License.

---

## Author

**Abhinav Dixit**

GitHub: https://github.com/your-username

---

⭐ If you found this project useful, consider giving it a star!
