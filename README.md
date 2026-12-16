# Library management CLI with a tree and max heap

A Python 3 console application that organizes books in a category tree and stores book orders in a custom max heap.

## Run

From the repository root, run:

```bash
python3 src/main.py
```

Use the numbered menu to add categories and books, search the catalog, print the category tree, place orders, or inspect the order heap. Choose option 12 to quit. The application stores its data in memory for the current session.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Data structures

- **Category tree.** Categories can contain books and subcategories. The application traverses the tree to find categories and display the hierarchy.
- **Order heap.** Higher-priced books have higher priority. For equal prices, later orders have higher priority.

The data structures and CLI are in [src/main.py](src/main.py).

## Reuse

This project is provided for educational purposes. You may reuse or modify the code with proper attribution.
