# 🏥 Patient & Doctor Portal  

A **Django-based web application** for user management with distinct roles for **Patients** and **Doctors**.  
The application includes a full authentication system, role-based dashboards, and a clean, intuitive interface.  

---

## 🚀 Key Features  

✅ **Dual User Roles**: Separate registration and dashboard experiences for Patients and Doctors.  
✅ **User Authentication**: Secure signup, login, and logout functionality.  
✅ **Automatic Redirection**:  
  - Root URL redirects to the login page.  
  - Users are redirected to their respective dashboards after signup/login.  
✅ **Strong Password Validation**:  
  - Minimum length: 8 characters  
  - At least one numeric digit  
  - At least one special character  
✅ **Profile Management**: Name, address, and profile picture upload during signup.  
✅ **Clean UI**: Simple, intuitive templates for smooth user experience.  

---

## 🛠️ Tech Stack  

- **Backend**: Django  
- **Frontend**: HTML, CSS (Django Templates)  
- **Database**: SQLite (default)  
- **Image Handling**: Pillow  

---

## 📦 Getting Started  

Follow these instructions to set up the project locally for development and testing.  

### 🔹 Prerequisites  
- Python 3.8+  
- `pip` (Python package manager)  
- `virtualenv` (recommended)  

---

### 🔹 Installation  

1. **Clone the repository:**  
   ```bash
   git clone https://your-repository-url.com/project-name.git
   cd project-name
   ```

2. **Create and activate a virtual environment:**  
   - On macOS/Linux:  
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   - On Windows:  
     ```bash
     python -m venv venv
     .\venv\Scripts\activate
     ```

3. **Install dependencies:**  
   ```bash
   pip install Django Pillow
   ```

4. **Apply database migrations:**  
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional):**  
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**  
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**  
   Open your browser and go to:  
   ```
   http://127.0.0.1:8000/
   ```
   You’ll be redirected to the login page.  

---

## 🌐 Application Endpoints  

| Endpoint                  | Description                                |
|---------------------------|--------------------------------------------|
| `/login/`                 | User login page                           |
| `/signup/`                | User signup page                          |
| `/dashboard/patient/`     | Dashboard for **Patient** users           |
| `/dashboard/doctor/`      | Dashboard for **Doctor** users            |
| `/logout/`                | Logout and redirect to login page         |
| `/admin/`                 | Django admin panel (requires superuser)   |

---
