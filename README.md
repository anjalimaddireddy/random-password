# 🔐 Random Password Generator (Command-Line)

This is a simple Python command-line application that generates a **random password** based on user-defined preferences, such as password length and character types (letters, numbers, symbols).

---

## 📋 Features

* Customizable password length
* User can choose to include:

  * ✅ Letters (a-z, A-Z)
  * ✅ Numbers (0-9)
  * ✅ Symbols (!@#\$%^&\*, etc.)
* Input validation for robust and user-friendly interaction
* Simple command-line interface

---

## 🧰 Requirements

* Python 3.x

No third-party libraries are required—only Python’s built-in modules (`random`, `string`).

---

## 🚀 How to Run

1. Save the script as `password_generator.py`.

2. Open a terminal or command prompt in the directory where the file is saved.

3. Run the script using:

```bash
python password_generator.py
```

---

## 💡 Example Usage

```
--- Random Password Generator (Command-Line) ---
Enter desired password length: 12
Choose character types to include (type 'yes' or 'no'):
Include letters (a-z, A-Z)? (yes/no): yes
Include numbers (0-9)? (yes/no): yes
Include symbols (!@#$%, etc.)? (yes/no): no

Generated Password: 1nKzvdEoReXs
```

---

## ⚠️ Input Validation

* Password length must be a **positive integer**
* At least one character type must be selected
* If invalid input is entered, the user is prompted to try again

---

## 🧪 Example Output

Depending on your choices, output may look like:

```
Generated Password: @4xL!98szW#Q
```

---

## 📁 File Structure

```
password_generator.py    # Main script
README.md                # Documentation
```

---
* Copying password to clipboard
* GUI version (e.g., with Tkinter)
