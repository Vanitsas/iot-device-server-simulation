# IoT Device-Server Simulation

This project simulates an IoT device (smart plug) generating data and sending it to a server using Python.  
It features real-time data flow and device status management.

## 🚀 Features

- **Real-time data sending**: Device terminal sends ON/OFF status and power consumption every 5 seconds.
- **Backend (Flask server)**: Receives and logs JSON data from the device.
- **Portfolio proof**: Terminal screenshots demonstrate the project in action.
- **Modular structure**: Device and server are separate files.

## 🗂 File Structure

project/
├── server.py # Backend server
├── device.py # IoT device simulation
├── device_basic.py # Offline device simulation
├── README.md # Project description
└── screenshots/
├── device-server-communication.png
└── project-structure.png


## 📸 Screenshots

**Real-time device → server communication:**

![Device-Server Communication](screenshots/device-server-communication.png)

**Project folder structure:**

![Project Structure](screenshots/project-structure.png)

## 🛠 Technologies Used

- Python 3.12
- Flask (Backend server)
- Requests (HTTP client)
- Terminal-based data simulation

## ⚡ How to Run

1. Install required libraries:
```bash
pip install flask requests
Run the server:

python server.py
In a new terminal, run the device:

python device.py
You should see data received in the server terminal and data being sent in the device terminal.

🎯 Key Learnings
Client → Server communication

JSON data format

Real-time data flow simulation

Basic IoT and backend workflow