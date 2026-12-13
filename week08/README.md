AI Tool Used: Gemini
Prompt Used:
Develop a modular Campus Cafe Order Desk program with three Python files: cafe.py (classes), storage.py (file I/O), and main.py (user interface). Implement OOP for MenuItem and Order, handle persistence with text files, and add error handling.
What did you change?
I separated the program into specific modules for data models, file operations, and user interaction. I also added validation to prevent crashes from invalid input.
Tests:
1. Discount Boundary Test: Placed an order with a subtotal of 299 TRY (no discount) and another with 300 TRY (10% discount applied, saving 30 TRY).
2. Stock Update & Persistence Test: Ran the program twice, placing orders. Verified that stock decreased in menu.txt and persisted across restarts.
3. Error Handling Test: Added a malformed line (Z99|Juice|drink|10|5) to menu.txt. The program skipped it without crashing.
Why three files?
Separating the program into three files improves maintainability and readability by applying the separation of concerns principle. cafe.py handles the data structures, storage.py manages file I/O, and main.py controls the user interface. This makes debugging easier and allows updating one part of the system without affecting the others.
