#  Running Tracker 

#### By: Saketh Reddy Kanchi (skanchi2@stevens.edu)
#### GitHub Repository: https://github.com/SakethKanchi/CS515-Project.git
This project is a RESTful API and web-based running tracker system built with Python and Flask.

The project consists of two services:
- Backend REST API (app.py)
- Front-end Web Dashboard (ui.py)
- Unified launcher (main.py)

---

## Features

### API Capabilities
- Register users
- Retrieve users by ID
- Delete users
- List all users
- Add run data
- List a user's runs
- Health check endpoint

### Web Dashboard
- Add users visually
- Search users by ID
- Delete users
- Add new runs
- View run history
- Display all users
- Bootstrap-powered interface

---

## Project Structure
```
📁
├── app.py
├── ui.py
├── main.py
├── requirements.txt
├── README.md
└── templates
    ├── base.html
    ├── dashboard.html
    └── result.html
```
---

#### Installation

Install dependencies:
`pip install -r requirements.txt`

---

## Running the App

Start everything at once:
`python main.py`

Start individually:
```
API:
python app.py

UI:
python ui.py
```
---

## Access URLs

API: http://127.0.0.1:5000  
UI: http://127.0.0.1:8000

---

## API Endpoints

POST /user  
GET /user/<user_id>  
DELETE /user/<user_id>  
GET /users  
PUT /runs/<user_id>  
GET /runs/<user_id>  
GET /health

---

## Issues & Challenges
#### 1. Handling In-Memory Storage
`Initially, some operations attempted to modify lists/dicts that had not been initialized for new users.`
- Fixed by adding checks and initializing run lists when creating a user.

#### 2. Cross-Service Communication
`The UI sometimes failed to reach the API when run separately.`
- Resolved by ensuring both services use consistent `host/port` values and handling connection exceptions.

#### 3. Template Rendering Bugs
`Some pages returned blank screens due to missing template variables.`
- Corrected by passing all required parameters to `render_template()`.

####  4. CORS / Port Confusion During Development
`Because API and UI run on different ports, requests occasionally broke.`
- Fixed by using absolute URLs `(http://127.0.0.1:5000/...)` inside `ui.py`.