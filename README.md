# Classroom Management System
A web-based Classroom Management System designed to organize classroom activities and provide separate dashboards for students and teachers.

## Technologies Used: 
1. Frontend: HTML, CSS
2. Backend: Python, Flask
3. Database: MySQL
4. Database Connectivity: mysql-connector-python
5. Password Security: Werkzeug

## Screenshots
**Login page**

<img width="1303" height="587" alt="image" src="https://github.com/user-attachments/assets/09d97c26-5465-4ee2-a7cc-0c46c982ff8b" />

**student dashboard **

<img width="1306" height="582" alt="image" src="https://github.com/user-attachments/assets/ecab9403-01af-401f-9a1e-31619ce83276" />

**teacher dashboard **

<img width="1307" height="579" alt="image" src="https://github.com/user-attachments/assets/fe591138-9a13-4f63-910e-5a123642fbfa" />

### Current Progress

1. Designed the login page using HTML and CSS.
2. Designed separate student and teacher dashboards.
3. Integrated Flask with the existing HTML pages.
4. Established a connection between Flask and MySQL.
5.Created the initial users table.
6. Implemented password hashing and login verification.
7. Implemented role-based redirection for student and teacher accounts.
8. Added session-based dashboard access restrictions.

#### The individual classroom management features are still under development.

## Setup and Run
1. Install the required Python packages:
     python -m pip install -r requirements.txt
2. Create a local .env file using .env.example as a reference. Add your own MySQL credentials and Flask secret key.
3. Create the database and tables by executing the SQL file inside the database folder in MySQL Workbench.
4. Run the Flask application:
    python app.py
5. Open your browser and visit:
    http://127.0.0.1:5000/

