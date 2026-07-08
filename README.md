# 🚌 Bus Tracking System

A simple Bus Tracking System developed using **Flask**, **Python**, **MySQL**, and **HTML**.

The project allows bus drivers to update their live location, while users can retrieve the latest location of a bus using its Bus ID.

---

## Features

- Live bus location updates
- Retrieve current bus location
- REST API implementation
- MySQL database integration
- Flask backend
- Simple HTML frontend

---

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS
- JavaScript (optional)

---

## Project Structure

```
BUS-TRACKING-SYSTEM/
│
├── app.py
├── index.html
├── README.md
└── requirements.txt (optional)
```

---

## Database

Database Name

```
bus_db
```

Example Table

```
Tracking
-------------
bus_id
latitude
longitude
speed
time_stamp
```

---

## API Endpoints

### Home

```
GET /
```

Returns the home page.

---

### Update Bus Location

```
POST /update_location
```

Example JSON

```json
{
    "bus_id": 101,
    "latitude": 17.385,
    "longitude": 78.486,
    "speed": 45
}
```

---

### Get Bus Location

```
GET /get_location/<bus_id>
```

Example

```
GET /get_location/101
```

Response

```json
{
    "bus_id":101,
    "latitude":17.385,
    "longitude":78.486,
    "speed":45
}
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/BUS-TRACKING-SYSTEM.git
```

Go to the project folder

```bash
cd BUS-TRACKING-SYSTEM
```

Install dependencies

```bash
pip install flask mysql-connector-python
```

Run the project

```bash
python app.py
```

The server will start on

```
http://127.0.0.1:5000
```

---

## Future Improvements

- Google Maps Integration
- Live GPS Tracking
- Driver Login
- User Authentication
- Admin Dashboard
- Bus Route Management

---

## Author

**Uday Kiran**

B.Tech Student
