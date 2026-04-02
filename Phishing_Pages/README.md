# Phishing Pages

## Overview

This project is a phishing-awareness demo built with Flask and JavaScript. It shows how a fake sign-in page can look convincing while teaching the user what warning signs to notice.

## Stack

- Python
- Flask
- JavaScript
- HTML/CSS

## How To Run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000`.

To go directly to the training page, open `http://127.0.0.1:5000/demo`.

## What It Does

- Serves a fake sign-in page for awareness training
- Uses JavaScript for client-side validation and feedback
- Sends demo data to a Flask endpoint
- Never stores real credentials
- Displays a lesson summary after submission

## Safe Scope

- Use only for awareness training, lab simulations, or defensive education.
- Use fake accounts and fake credentials only.
- Do not collect, store, or transmit real credentials.
