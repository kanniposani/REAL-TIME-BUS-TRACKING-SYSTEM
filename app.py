from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

# DB Connection
# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="udaykiran",
#     database="bus_db"
# )
conn = mysql.connector.connect(
  host="localhost",
  user="root",
  password="YOUR_PASSWORD",
  database="bus_db"
)
cursor = conn.cursor()
@app.route('/')
def home():
    return """
    <h2>🚍 Bus Tracking System</h2>
    <p>Use /get_location/&lt;bus_id&gt; to track bus</p>
    """

# 🔹 Insert location (Driver updates)
@app.route('/update_location', methods=['POST'])
def update_location():
    data = request.json
    bus_id = data['bus_id']
    lat = data['latitude']
    lon = data['longitude']
    speed = data['speed']

    query = """
    INSERT INTO Tracking (bus_id, latitude, longitude, speed)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (bus_id, lat, lon, speed))
    conn.commit()

    return jsonify({"message": "Location updated"})

# 🔹 Get latest location (User view)
@app.route('/get_location/<int:bus_id>', methods=['GET'])
def get_location(bus_id):
    query = """
    SELECT latitude, longitude, speed, timestamp
    FROM Tracking
    WHERE bus_id=%s
    ORDER BY timestamp DESC
    LIMIT 1
    """
    cursor.execute(query, (bus_id,))
    result = cursor.fetchone()

    if result:
        return jsonify({
            "latitude": result[0],
            "longitude": result[1],
            "speed": result[2],
            "time": result[3]
        })
    else:
        return jsonify({"message": "No data"})

if __name__ == '__main__':
    app.run(debug=True)