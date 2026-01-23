🛒 Market — Django + TailwindCSS
Market is a web application built with Django and styled using TailwindCSS.
The project uses a clean separation between CSS source files (assets/) and compiled static files (static/).

🚀 Features
Django backend

TailwindCSS for modern and efficient styling

Source CSS stored in assets/input.css

Compiled CSS output in static/css/main.css

Static file support: CSS, JS, images

Production‑ready configuration (collectstatic)

📁 Project Structure
Kod
market/
│
├── assets/
│ └── input.css
│
├── static/
│ ├── css/
│ │ └── main.css
│ ├── img/
│ └── js/
│
├── staticfiles/ # generated automatically by collectstatic
├── apps/
├── market/
├── templates/
├── manage.py
└── ...
⚙️ Installation & Setup

1. Clone the repository
   bash
   git clone https://github.com/yurek9/Market.git
   cd Market
            
   🐍 2. Install Python dependencies
   Create a virtual environment:
   bash
   python -m venv venv
   Activate it:
   Windows:

bash
venv\Scripts\activate
Linux/macOS:

bash
source venv/bin/activate
Install required packages:
pip install -r requirements.txt

🎨 3. Install TailwindCSS dependencies
Make sure you have Node.js installed:
https://nodejs.org/

Install project dependencies:
npm install

🛠️ 4. TailwindCSS Compilation
Development mode (watch):
npm run dev
Production build:
npm run build

🧩 5. Run Django
python manage.py migrate
python manage.py runserver
Your app will be available at:
http://127.0.0.1:8000/

📦 6. Prepare for production
python manage.py collectstatic

📝 License
Private / educational project.
Feel free to adjust this section as needed.
