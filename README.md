# 📇 Contact Management System (CLI)

A clean, modular command-line **Contact Management System** written in Python. Built with zero external dependencies, it manages contacts in memory as a list of dictionaries (`name`, `phone`, `email`) with input validation and safe deletion rules.

---

## ✨ Features

- **Add Contacts:** Captures `name`, `phone`, and `email` with empty-name validation.
- **View All Contacts:** Displays every stored contact in a clean, numbered list via a shared `print_contact` formatter.
- **Smart Search:** Performs case-insensitive partial matching across both names and phone numbers, returning all matching entries.
- **Safe Deletion:** Requires a case-insensitive **exact match** on name or phone number to prevent accidental deletions.
- **Defensive Menu Loop:** Validates menu choices (`1`–`5`) in a single check and encapsulates state inside `main()` with an `if __name__ == "__main__":` entry guard.

---

## 📁 Project Structure

```text
contact-book/
├── main.py          # Core CLI loop, CRUD operations, and display helper
├── README.md        # Project documentation
└── .gitignore       # Ignores Python cache, virtual environments, and editor files