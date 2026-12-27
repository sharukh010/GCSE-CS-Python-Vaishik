# **Python Practice Task: ATM Simulator**

**Difficulty:** Beginner\
**Concepts:** `while` loop, `if-elif-else`, `break`, `continue`

## **Problem Statement**

Create a simple ATM simulator using Python. The program should allow a user to check their balance, deposit money, and withdraw money until they choose to exit.

### **Initial Balance**

- Set the initial balance to ₹5,000.
- Display the ATM menu repeatedly until the user chooses to exit.

### **1. ATM Menu**

```plaintext
================================
          ATM MACHINE
================================
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
================================

Enter your choice:
```

### **2. Requirements**

**Option 1: Check Balance**

\- Display the current account balance.

**Option 2: Deposit Money**

- Ask the user to enter the deposit amount.
- If the amount is less than or equal to zero, display an error message.
- Otherwise, add the amount to the balance.

**Option 3: Withdraw Money**

- Ask the user to enter the withdrawal amount.
- If the amount is less than or equal to zero, display an error.
- If the withdrawal amount exceeds the balance, display insufficient balance.
- Otherwise, deduct the amount.

**Option 4: Exit**

- Display a goodbye message.
- Terminate the loop using `break`.

**Invalid Option:**

\- Display an invalid choice message.

### **3. Additional Challenges**

Complete these challenges after implementing the basic program:

1. Allow only 3 withdrawal attempts. Use `continue` when the withdrawal amount is invalid.
2. If the user enters an invalid menu option, skip the remaining statements in that iteration using `continue`.
3. Display the total number of successful transactions when the user exits.
4. Prevent the user from depositing or withdrawing negative amounts.

### **Sample Output**

```plaintext
================================
          ATM MACHINE
================================
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit
================================

Enter your choice: 1

Current Balance: ₹5000

Enter your choice: 2

Enter deposit amount: 2000
₹2000 deposited successfully!

Enter your choice: 3

Enter withdrawal amount: 1000
Please collect your cash!

Enter your choice: 1

Current Balance: ₹6000

Enter your choice: 4

Thank you for using our ATM!
Have a nice day!
```

### **Rules**

- Use only variables, `while`, `if-elif-else`, `break`, and `continue`.

**Goal:** Solve the basic requirements first, then attempt the additional challenges without looking for a solution.