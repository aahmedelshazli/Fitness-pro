Project Description
Fitness Pro is a non-trivial web application designed to help users manage their physical health. It provides a structured database for workouts (Gym and Home) and a dynamic nutrition calculator. The app features user registration and session management to provide a personalized experience.

Technologies Used
Backend: Python with Flask Framework.

Database: SQLAlchemy (ORM) with SQLite for data persistence.

Frontend: HTML5, CSS3 (using Grid Layout), and JavaScript.

Key Features
User Authentication: Sign-up system that stores user data securely in a database.

Data Persistence: All user profiles and exercises are stored in a relational database, surviving program restarts.

Exercise Library: A filtered collection of workouts with embedded video tutorials.

Nutrition Calculator: A real-time tool to calculate daily caloric and protein needs.

How to Run
Install dependencies: pip install flask flask-sqlalchemy.

Initialize the database: Run python setup_db.py.

Start the application: Run python app.py.

Access the app at http://127.0.0.1:5000.