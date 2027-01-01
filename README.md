# Console_Registration_System
---

A small console registration and login system written in Python.

This is a learning project I'm working on to test out new knowledge and features. 

> **Warning:** This project is not secure. Do **NOT** enter real passwords or personal data.

## Features
---
* User registration and login
* Data validation and working with a .JSON File to store user data
* Automatic .JSON file creation
* Handling invalid user input

## Requirements:
---
* Python 3.10+
## How to run
---
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd source
python3 main.py
```

## Project status

Early version. It has not been fully tested yet and may contain bugs. There are no automated tests so far.

## Planned features

* Testing with pytest and bug fixing
* Better input validation and password strength check
* Password hashing
* Account management (change password, delete account)
* Logging
* Database integration
* Graphical or web interface