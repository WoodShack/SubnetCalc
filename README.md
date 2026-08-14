IPv4 Subnet Calculator

A Django web application that calculates subnet information from an IPv4
address and a CIDR value or subnet mask.

Team

Scott: Backend development, subnet calculation logic, Django views, input validation
Daniel: Frontend development, HTML and CSS templates, results display
Michael: Integration and testing, connecting frontend and backend, documentation

Setup

1. Create a virtual environment
   python3 -m venv venv
   source venv/bin/activate

2. Install dependencies
   pip install -r requirements.txt

3. Run the development server
   python3 manage.py runserver

4. Open a browser and go to
   http://127.0.0.1:8000/

Running Tests

python3 manage.py test

Project Structure

subnetcalc/          Django project settings and root urls
calculator/          The main app
calculator/views.py       Handles form submission and rendering results
calculator/forms.py       Validates IP addresses and CIDR/mask input
calculator/subnet_logic.py  Core subnet calculation functions using ipaddress
calculator/tests.py        Unit tests for logic, forms, and views
calculator/templates/      HTML templates
calculator/static/         CSS styling

Features

Accepts an IPv4 address in standard dotted format
Accepts either CIDR notation such as /24 or a full subnet mask such as 255.255.255.0
Displays network address, broadcast address, subnet mask, wildcard mask, IP class, total addresses, usable host count, first and last usable host, and binary representation
Validates input and shows clear error messages for invalid addresses or masks
