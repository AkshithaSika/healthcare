# 🏥 Healthcare Management System (MongoDB)

The **Healthcare Management System** is a web-based application designed to manage patient records, appointments, and medical data efficiently. This project uses **MongoDB** as the database to store and manage healthcare information in a secure and scalable way.

---

## ✨ Features

* 👤 Patient registration and management
* 📅 Appointment scheduling
* 🧾 Medical records storage
* 🗂️ Doctor and staff management
* 🔐 Secure data handling

---

## 🛠️ Technologies Used

* Frontend: HTML, CSS, JavaScript (or your chosen frontend framework)
* Backend: Node.js, Express.js
* Database: MongoDB (NoSQL)
* ORM: Mongoose

---

## 📂 Project Structure

```bash
healthcare-system/
│
├── models/
├── routes/
├── controllers/
├── config/
├── views/ (or client/ if separated)
├── public/
├── seed/ (optional: seed scripts)
└── server.js (or app.js)
```

---

## ✅ Prerequisites

Make sure you have the following installed on your system:

* Node.js (v14+ recommended)
* npm or yarn
* MongoDB (local) **OR** a MongoDB Atlas connection string
* Git

---

## 🔧 Environment Variables

Create a `.env` file in the project root with the following example values (adjust to your setup):

```env
PORT=3000
MONGO_URI=mongodb://localhost:27017/healthcare_db
JWT_SECRET=your_jwt_secret_here
NODE_ENV=development
```

If using MongoDB Atlas, replace `MONGO_URI` with your connection string.

---

## 🚀 Step-by-step Commands to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/your-username/healthcare-system.git
cd healthcare-system
```

### 2. Install dependencies

Using npm:

```bash
npm install
```

Using yarn:

```bash
yarn install
```

### 3. Configure environment

Create a `.env` file (see the example in **Environment Variables** above) and save it in the project root.

### 4. (Local MongoDB) — Start MongoDB service

**Linux (systemd)**

```bash
sudo systemctl start mongod
sudo systemctl status mongod
```

**macOS (Homebrew)**

```bash
brew services start mongodb-community
```

**Windows**

* If installed as a service: start "MongoDB" from Services, or
* Use `mongod` from Command Prompt/PowerShell (pointing to your data directory):

```powershell
mongod --dbpath "C:\data\db"
```

> If you're using MongoDB Atlas, skip this step — your cloud DB is already running.

### 5. (Optional) Seed the database

If your repo includes seed scripts to populate sample patients/doctors/appointments, run:

```bash
npm run seed
```

*(If `npm run seed` is not defined, check `seed/` scripts or run a custom node script: `node seed/seed.js`)*

### 6. Start the server

Development (with nodemon if available):

```bash
npm run dev
# or
npx nodemon server.js
```

Production:

```bash
npm start
```

Add these scripts to your `package.json` if not present:

```json
"scripts": {
  "start": "node server.js",
  "dev": "nodemon server.js",
  "seed": "node seed/seed.js"
}
```

### 7. Open the app in your browser

```
http://localhost:3000
```

(Change the port if you set a different `PORT` in `.env`.)

---

## 🧠 How It Works (Quick Overview)

* The backend (Express) exposes RESTful APIs (`/api/patients`, `/api/appointments`, `/api/doctors`, etc.).
* Mongoose defines schemas and handles communication with MongoDB.
* Frontend consumes the APIs to display/manage records. Authentication (JWT) protects private routes.

---

## 📌 Future Improvements

* Add authentication and authorization (role-based access for Admin/Doctor/Patient)
* Integrate file upload for medical reports
* Add email/SMS appointment reminders
* Add docker-compose for easy local deployment

---

## 👨‍💻 Author

**Akshu**
GitHub: [[https://github.com/your-username](https://github.com/AkshithaSika/healthcare)

