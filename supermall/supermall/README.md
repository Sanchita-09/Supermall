## SuperMall – A Simple Multi-Vendor Shopping Platform (Django and Python)

SuperMall is a project I built to understand how real online marketplaces work.
It has three types of users — SuperAdmin, Merchant, and Customer — each with their own dashboards and actions.
The goal was to create a smooth shopping flow where merchants can sell products and users can place orders easily.

## What This Project Can Do
1. Customer Features
Create an account and log in
Explore shops and products
Check available offers
Add items to wishlist
Place orders and view order history
Read announcements
Update their profile

2. Merchant Features
Access a merchant dashboard
Add a shop and upload products
Edit or delete product listings
Create and manage offers
See all orders placed in their shop
Mark orders as Delivered
View announcements
Edit their profile

3. SuperAdmin Features
Approve or reject merchant registrations
Manage users and shop
Edit or delete offers
Post announcements for everyone
View overall platform activity

## Tech Used

1.Python & Django – backend
2.SQLite – database (can switch to PostgreSQL)
3.HTML, CSS – design
4.Django Auth System – login & roles

## How to Run This Project (Simple Steps)
1. Clone the project
git clone https://github.com/Sanchita-09/Supermall
cd supermall

2. Create a virtual environment
python -m venv venv
venv\Scripts\activate

3. Install packages
pip install -r requirements.txt

4. Migrate the database
python manage.py migrate

5. Create an admin user
python manage.py createsuperuser

6. Run the server
python manage.py runserver

Open: http://127.0.0.1:8000/

How to Run This Project (Simple Steps)
1. Clone the project
git clone https://github.com/Sanchita-09/supermall
cd supermall

2. Create a virtual environment
python -m venv venv
venv\Scripts\activate

3. Install packages
pip install -r requirements.txt

4. Migrate the database
python manage.py migrate

5. Create an admin user
python manage.py createsuperuser

6. Run the server
python manage.py runserver

Open: http://127.0.0.1:8000/

## ScreenShots
![Home page](Screenshots/Home_page.png)
![Login](Screenshots/Login_page.png)
![Admin Dashboard](Screenshots/Admin_dashboard.png)
![View Shops](Screenshots/View_shops.png)
![View products](Screenshots/View_products.png)


## SuperMall is a full-stack Django project that demonstrates role-based access, CRUD operations, and order management in a clean and simple way.
## It’s perfect for learning and as a portfolio project to showcase your web development skills