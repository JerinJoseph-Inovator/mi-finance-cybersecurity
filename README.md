# mi-finance — Cyber Security Base 2026

A Django-based personal finance application developed for the Cyber Security Base 2026 course project.

The application allows users to register, log in, and manage personal expenses. It intentionally contains five security vulnerabilities based on the **OWASP Top 10:2021**. Each vulnerability is demonstrated with an insecure implementation and a corresponding security fix.

## Table of Contents

- [OWASP Top 10:2021 Vulnerabilities](#owasp-top-102021-vulnerabilities)
- [Test Accounts](#test-accounts)
- [Installation and Setup](#installation-and-setup)
- [Security Vulnerabilities and Fixes](#security-vulnerabilities-and-fixes)
  - [Flaw 1 — A01: Broken Access Control](#flaw-1--a01-broken-access-control)
  - [Flaw 2 — A02: Cryptographic Failures](#flaw-2--a02-cryptographic-failures)
    - [Switching to the Secure Implementation](#switching-to-the-secure-implementation)
    - [Restoring the Vulnerable Implementation](#restoring-the-vulnerable-implementation)
  - [Flaw 3 — A03: Injection](#flaw-3--a03-injection)
  - [Flaw 4 — A07: Identification and Authentication Failures](#flaw-4--a07-identification-and-authentication-failures)
  - [Flaw 5 — A09: Security Logging and Monitoring Failures](#flaw-5--a09-security-logging-and-monitoring-failures)
- [Screenshots](#screenshots)

## OWASP Top 10:2021 Vulnerabilities

| No. | OWASP Category | Vulnerability Demonstrated |
|---|---|---|
| 1 | A01: Broken Access Control | Insecure Direct Object Reference (IDOR) |
| 2 | A02: Cryptographic Failures | Sensitive IBAN information stored in plaintext |
| 3 | A03: Injection | SQL injection through unsafe query construction |
| 4 | A07: Identification and Authentication Failures | Missing protection against repeated login attempts |
| 5 | A09: Security Logging and Monitoring Failures | Missing successful-login security audit events |

## Test Accounts

The application includes two demo accounts for testing:

| Username | Password |
|---|---|
| alice | redqueen |
| bob | squarepants |

Alice and Bob are used to demonstrate access-control issues and other security behaviours.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/JerinJoseph-Inovator/mi-finance-cybersecurity.git
cd mi-finance-cybersecurity
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the main packages manually:

```bash
pip install django cryptography django-axes requests
```

### 4. Configure Django

The application reads its Django secret key from the `DJANGO_SECRET_KEY` environment variable.

Generate a development key:

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

Do not commit real secret keys to the repository.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create demo accounts and expenses

```bash
python manage.py create_demo_data
```

Run this command before performing the A02 encryption steps. The demo-data command creates or updates the demo users and their IBAN values.

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application:

`http://127.0.0.1:8000/`

## Security Vulnerabilities and Fixes

The source code contains both implementations for each vulnerability:

- **VULNERABLE IMPLEMENTATION:** Active by default.
- **THE FIX:** Commented out.

To demonstrate a vulnerability, use the vulnerable implementation.

To demonstrate the fix, comment out the vulnerable implementation and uncomment the corresponding secure implementation.

For the final submission, restore the original state: the vulnerable implementation should be active and the fix should remain commented out.

### Flaw 1 — A01: Broken Access Control

**Vulnerability: Insecure Direct Object Reference (IDOR)**

The expense editing functionality retrieves an expense using its ID without checking whether the currently authenticated user owns that expense.

An attacker can potentially access or modify another user's expense by changing the expense ID in the URL.

**How to test:**

1. Log in as Alice.
2. Open one of Alice's expenses.
3. Note the expense ID in the URL.
4. Log out and log in as Bob.
5. Change the expense ID in the URL to Alice's expense ID.
6. Observe whether Bob can access or modify Alice's expense.

**The fix:**

The secure implementation retrieves the expense using both its ID and the currently authenticated user.

This ensures that users can only access expenses belonging to their own accounts.

**Source file:** `expenses/views.py`

### Flaw 2 — A02: Cryptographic Failures

**Vulnerability: Sensitive IBAN information stored in plaintext**

The application stores users' IBAN values directly in the database without encryption.

Anyone who obtains access to the database can read the IBAN information.

**How to test the vulnerable implementation:**

1. Make sure the vulnerable implementation is active.
2. Log in using a demo account.
3. Inspect the database using SQLite.
4. Observe that the IBAN is stored in readable plaintext.

**The fix:**

The secure implementation uses Fernet authenticated encryption from the Python `cryptography` library.

The application encrypts IBAN values before saving them to the database and decrypts them when displaying them.

The encryption key is stored outside the project directory:

```text
~/.config/mi-finance/fernet.key
```

#### Switching to the Secure Implementation

**Step 1: Back up the database**

Before changing the encryption state, make a database backup:

```bash
cp db.sqlite3 db_a02_backup.sqlite3
```

Keep this backup private and do not upload it to GitHub.

**Step 2: Generate the encryption key**

Run:

```bash
python manage.py generate_fernet_key
```

The command creates the Fernet key in the user's configuration directory.

The key is not stored in the project repository.

Generate the key only once. Keep the same key when encrypting and decrypting the database.

**Step 3: Activate the secure implementation**

In `accounts/models.py`, activate the secure implementation of `display_iban` and comment out the vulnerable plaintext implementation.

In `accounts/forms.py`, activate the `encrypt_iban` implementation in the `save()` method and comment out the vulnerable implementation.

**Step 4: Encrypt existing IBAN values**

Run:

```bash
python manage.py encrypt_ibans
```

The command encrypts existing plaintext IBAN values in the database.

**Step 5: Verify encryption**

Inspect the database again.

The IBAN values should now appear as encrypted ciphertext rather than readable account numbers.

Log in to the application and verify that the IBAN is still displayed correctly. The application should decrypt it when retrieving the value.

#### Restoring the Vulnerable Implementation

To restore the vulnerable implementation for the final submission:

1. Activate the plaintext implementation in `accounts/models.py`.
2. Activate the plaintext implementation in `accounts/forms.py`.
3. Comment out the encryption and decryption implementations.
4. Run:

```bash
python manage.py decrypt_ibans
```

The command decrypts the existing encrypted IBAN values in the database.

The database should now contain plaintext IBAN values again.

**Important:** Do not delete or regenerate the Fernet key while encrypted values still exist. Without the original key, those values cannot be decrypted.

**Source files:**
- `accounts/models.py`
- `accounts/forms.py`
- `accounts/encryption.py`

### Flaw 3 — A03: Injection

**Vulnerability: SQL Injection**

The expense search functionality constructs an SQL query by concatenating user-supplied search input directly into the query string.

An attacker can manipulate the SQL query by providing specially crafted input.

**How to test:**

1. Log in to the application.
2. Open the expense list.
3. Use the search field to submit specially crafted SQL input.
4. Observe how the application processes the input and whether the query can be manipulated.

**The fix:**

The secure implementation uses Django ORM filtering instead of directly constructing SQL queries.

The ORM handles user input as data rather than executable SQL.

**Source file:** `expenses/views.py`

### Flaw 4 — A07: Identification and Authentication Failures

**Vulnerability: Missing protection against repeated login attempts**

The login functionality does not enforce server-side protection against repeated failed login attempts.

An attacker can repeatedly submit password guesses without being automatically blocked by the application.

**How to test:**

1. Open the login page.
2. Use the provided test account.
3. Submit multiple incorrect passwords.
4. Observe whether the application continues accepting login attempts without locking out the account or source IP.

The included `password_test.py` script can also be used to demonstrate repeated password attempts.

**The fix:**

The secure implementation uses `django-axes` to protect the login functionality.

The intended configuration is:

- Maximum failed attempts: 5
- Lockout duration: 10 minutes
- Lockout based on username and IP address

**Source file:** `config/settings.py`

### Flaw 5 — A09: Security Logging and Monitoring Failures

**Vulnerability: Missing successful-login security audit events**

The application does not record successful login events in its security-event database.

Without these records, administrators have limited visibility into successful authentication activity.

**How to test:**

1. Log in to the application using a demo account.
2. Open the Django Admin page.
3. Navigate to Security Events.
4. Observe that no successful-login event has been recorded.

**The fix:**

The secure implementation creates a `SecurityEvent` database record after a successful login.

The record includes:

- Username
- Event type
- IP address
- Timestamp

Administrators can view and search these events through Django Admin.

To access Django Admin, create an administrator account:

```bash
python manage.py createsuperuser
```

**Source files:**
- `accounts/views.py`
- `accounts/models.py`
- `accounts/admin.py`

## Screenshots

The `screenshots/` directory contains before-and-after demonstrations for all five vulnerabilities.

| Vulnerability | Before Fix | After Fix |
|---|---|---|
| Flaw 1 — A01 | [View screenshot](screenshots/flaw-1-before-1.png) | [View screenshot](screenshots/flaw-1-after-1.png) |
| Flaw 2 — A02 | [View screenshot](screenshots/flaw-2-before-1.png) | [View screenshot](screenshots/flaw-2-after-1.png) |
| Flaw 3 — A03 | [View screenshot](screenshots/flaw-3-before-1.png) | [View screenshot](screenshots/flaw-3-after-1.png) |
| Flaw 4 — A07 | [View screenshot](screenshots/flaw-4-before-1.png) | [View screenshot](screenshots/flaw-4-after-1.png) |
| Flaw 5 — A09 | [View screenshot](screenshots/flaw-5-before-1.png) | [View screenshot](screenshots/flaw-5-after-1.png) |

The screenshots demonstrate the application behaviour before and after applying the corresponding security fixes.

**Note:** This README was prepared with assistance from LLM