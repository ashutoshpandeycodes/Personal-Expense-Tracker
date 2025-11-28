# Personal Expense Tracker

### Problem Statement
As a student, it is really easy to lose track of where my pocket money goes. I noticed that by the end of the month, I often didn't know how much I had spent on food versus travel. I didn't want to download a complicated app with ads just to note down simple costs. I wanted to build my own tool to solve this.

### Project Description
This is a Python-based console application that helps users track their daily spending. The main goal of the project was to create a program that is persistent—meaning it remembers your data even after you close it.

**The program allows the user to:**

* **Add Expenses:** You can enter an amount, pick a category (like Food or Travel), and add a description.

* **Set a Budget:** You can set a monthly limit (e.g., 5000). The program automatically checks if you are over budget every time you add a new item and warns you.

* **View Reports:** It calculates the total money spent and groups it by category so you can see exactly where your money is going.

* **Save Data:** I used the `json` module to save all the records to a file named `my_expenses.json`. This acts as a simple database.

### Technical Concepts Used
* **File Handling:** Reading and writing to JSON files so data isn't lost.

* **OOP (Object Oriented Programming):** I used a class `ExpenseTracker` to keep the functions and variables organized together.

* **Error Handling:** I used `try/except` blocks to make sure the program doesn't crash if the user accidentally types text instead of a number.

* **Lists and Dictionaries:** Used to store the expense entries and calculate the category totals.

### Future Scope
In the future, I could improve this by adding a graphical interface (GUI) or by adding a feature to show a bar chart of the spending.
Thank you for reading.
