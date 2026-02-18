# 📚 Library Management System (Tree + Max Heap)
 
 ---

 ## 📌 Overview

This project is a console-based **Library Management System** implemented in Python.

It demonstrates practical use of fundamental data structures including:

- Tree (for hierarchical category management)
- Max Heap (for priority-based ordering system)
- Object-Oriented Programming (OOP)

The system allows users to manage book categories, store books, search, and process prioritized book orders.

---

## 🧠 Data Structures Used

### 1️⃣ Tree Structure

Categories are implemented using a general tree structure:

- Each category can contain:
  - Subcategories
  - Books
- The root node is "Library"
- Recursive search is used to locate categories
- The tree can be printed hierarchically

### 2️⃣ Max Heap (Priority Queue)

Orders are stored in a custom-built Max Heap.

Priority rules:

1. Higher book price → higher priority  
2. If prices are equal → later order time → higher priority  

This ensures more valuable and recent orders are processed first.
 
---

## 🛠 Features

### 📂 Category Management

- Add category
- Add subcategory
- Delete category
- Display category tree structure

### 📖 Book Management

- Add book to a category
- Delete book
- Search for a book
- List all books
- List books from a specific category

### 🛒 Ordering System

- Order a book
- Orders stored in Max Heap
- Display orders sorted by priority

---

## 🏗 Class Structure

### TreeNode

Base class for tree hierarchy:

- Parent/child relationship
- Level detection
- Recursive tree printing

### Category (inherits TreeNode)

- Contains subcategories and books
- Implements recursive category search
- Supports add/delete operations

### Book

Stores:

- Name
- Author
- Price

### Order (inherits Book)

Adds:

- Timestamp for heap priority comparison

### Max_Heap

Custom heap implementation:

- Heapify operation
- Insert operation
- Priority comparison logic

---

## ▶️ How to Run

```bash
python main.py
```
The program runs in interactive console mode with a menu-driven interface.

---

## 📜 Menu Options

```markdown
1. Add a Category  
2. Add a Subcategory  
3. Add a Book  
4. Delete a Category  
5. Delete a Book  
6. List All Books  
7. Search a Book  
8. List Books from a Category  
9. Order a Book  
10. Show Orders  
11. Display Library Tree  
12. Quit  
```

---

## 📁 Repository Structure

```
library-management-tree-heap/
    ├── src/        # Source file (Python)
    └── README.md
```

---

## 🎓 Concepts Demonstrated

- Object-Oriented Programming
- Recursive Tree Traversal
- Custom Heap Implementation
- Priority Queue Logic
- Hierarchical Data Modeling
- CLI Application Design

---

## 🚀 Educational Purpose

This project is designed to demonstrate how multiple data structures can be integrated into a functional application.

It showcases:

- Tree-based hierarchy modeling
- Heap-based priority ordering
- Algorithmic thinking
- Structured program design

---

## 🔒 License

This project is provided for educational purposes. You may reuse or modify the code with proper attribution.

---
