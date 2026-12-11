# Age Checker

A simple Python program that validates user input and categorizes ages into predefined age groups.

### Age Categories
- **Child:** Under 13
- **Minor / Teenager:** 13–17
- **Adult:** 18–64
- **Senior:** 65+

### Uses
- Age classification.
- Voting, drinking, and legal age eligibility checks.

### Sample Output
```text
Enter your age: 21
Adult (18–64)
```

### Technical Details
- **Language:** Python 3
- **Validation:** Rejects negative and non-numeric input.
- **Error Handling:** Uses `try-except` to handle invalid input.
- **Logic:** Uses conditional statements (`if`, `elif`, `else`).

### Run
```bash
python agecheck.py
```
