# Crowdfund Console

A Django-based web application for managing crowd-funding campaigns.

## Features

-   User registration with email activation
-   Login with email and password
-   Egyptian phone number validation
-   CRUD operations for projects
-   Project ownership and permissions
-   Pagination for project list
-   Sample data generation command

## Local Development Setup

### 1. Prerequisites

-   Python 3.8+
-   `venv` module

### 2. Clone the Repository

```bash
git clone <repository-url>
cd crowdfund-console
```

### 3. Create and Activate Virtual Environment

-   **Windows:**

    ```bash
    py -m venv .venv
    .\.venv\Scripts\activate
    ```

-   **macOS / Linux:**

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create `.env` file

Create a `.env` file in the `crowdfund_console` project root. You can copy the example file:

```bash
cp .env.example .env
```

This file will be used to store environment variables. The default `SECRET_KEY` is insecure and should be changed for production.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create a Superuser (Optional)

To access the Django admin panel, create a superuser:

```bash
python manage.py createsuperuser
```

### 8. Populate with Sample Data

To populate the database with sample users and projects, run the custom management command:

```bash
python manage.py create_sample_data
```

This will create 5 users and 10 projects. The user credentials are:
-   **Email:** `user0@example.com` to `user4@example.com`
-   **Password:** `password123`

### 9. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`.

## User Registration and Activation

1.  Navigate to `http://127.0.0.1:8000/accounts/register/`.
2.  Fill in the registration form and submit.
3.  An activation email will be printed to the console where `runserver` is running. It will look like this:

    ```
    Content-Type: text/plain; charset="utf-8"
    MIME-Version: 1.0
    Content-Transfer-Encoding: 7bit
    Subject: Activate your Crowdfund Console account
    From: webmaster@localhost
    To: your.email@example.com
    Date: ...

    Hi <First Name>,

    Thank you for registering for Crowdfund Console.

    Please click the link below to activate your account:
    http://127.0.0.1:8000/accounts/activate/<uidb64>/<token>/

    If you did not sign up for this account, you can ignore this email.

    Thanks,
    The Crowdfund Console Team
    ```

4.  Copy the activation link from the console and open it in your browser.
5.  Your account will be activated, and you can now log in.

## Running Tests

To run the unit tests, use the following command:

```bash
python manage.py test
```
