# Queue Ticketing System

A web app for managing a service queue: customers take a ticket, staff call the next number, and a screen shows who is being served.

Built with Python, Flask and SQLite.

## Screenshots

### Take a ticket
![Home page](screenshots/home.png)

### Staff desk
![Staff page](screenshots/staff.png)

### Now serving
![Display screen](screenshots/display.png)

## Features

- Take a numbered ticket
- Call the next customer, first come, first served
- Now-serving display that refreshes every 3 seconds
- Unit tests for the queue order and empty queue

## Run it (Windows PowerShell)

```powershell
git clone https://github.com/JKisaaka/queue-system.git
cd queue-system
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Pages

- http://127.0.0.1:5000 : take a ticket
- http://127.0.0.1:5000/staff : call the next ticket
- http://127.0.0.1:5000/display : now serving

## Run the tests

```powershell
python -m unittest -v
```

## Planned

- Staff login
- Better styling
- Daily ticket number reset