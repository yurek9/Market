# 🛒 Market — Django + TailwindCSS

Market to aplikacja webowa oparta na Django, zintegrowana z TailwindCSS do szybkiego i nowoczesnego stylowania.  
Projekt wykorzystuje oddzielone źródła CSS (`assets/`) oraz gotowe pliki statyczne (`static/`).

---

## 🚀 Funkcje projektu

- Django jako backend
- TailwindCSS jako system stylowania
- Oddzielone źródła CSS (`assets/input.css`)
- Kompilacja do `static/css/main.css`
- Obsługa statycznych plików: CSS, JS, IMG
- Konfiguracja gotowa pod produkcję (`collectstatic`)

---

## 📁 Struktura projektu

market/
│
├── assets/
│   └── input.css
│
├── static/
│   ├── css/
│   │   └── main.css
│   ├── img/
│   └── js/
│
├── staticfiles/        # generowane automatycznie przez collectstatic
├── apps/
├── market/
├── templates/
├── manage.py
└── ...

---

## ⚙️ Instalacja i uruchomienie

### 1. Klonowanie repozytorium


---

## 🐍 2. Instalacja zależności Python

Utwórz środowisko:


Aktywuj:

- Windows:

Zainstaluj zależności:

---

## 🎨 3. Instalacja zależności TailwindCSS


---

## 🛠️ 4. Kompilacja Tailwinda

### Tryb deweloperski (watch):


### Build produkcyjny:


---

## 🧩 5. Uruchomienie Django


---

## 📦 6. Przygotowanie do produkcji

python manage.py  collectstatic


---

## 📝 Licencja

Projekt prywatny / edukacyjny.  
Możesz dostosować tę sekcję według potrzeb.



