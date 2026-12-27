# **Python Practice Project: Movie Ticket Booking System**

**Difficulty:** Beginner\
**Concepts:** `while` loop, `if-elif-else`, `break`, `continue`, variables, arithmetic operators.

## **1. Problem Statement**

Create a simple Movie Ticket Booking System where users can view available movies, book tickets, check their total bill, and exit the application.

The application should continue running until the user chooses to exit.

## **2. Initial Setup**

- Movie 1: Pushpa 2 — ₹200 per ticket
- Movie 2: Kalki 2898 AD — ₹180 per ticket
- Movie 3: Devara — ₹150 per ticket
- Initially, assume all movies have 50 available seats.

## **3. Application Menu**

Display the following menu repeatedly:

```plaintext
====================================
       MOVIE TICKET BOOKING
====================================

1. View Movies
2. Book Tickets
3. Check Booking Summary
4. Cancel Booking
5. Exit

====================================
Enter your choice:
```

## **4. Functional Requirements**

**Option 1: View Movies**

Display all available movies with their ticket prices.

```plaintext
Available Movies:

1. Pushpa 2     - ₹200
2. Kalki 2898 AD - ₹180
3. Devara       - ₹150
```

**Option 2: Book Tickets**

- Ask the user to select a movie.
- Ask how many tickets they want to book.
- If the number of tickets is less than or equal to zero, display an error.
- If the requested tickets exceed available seats, display an error.
- Otherwise:
  - Calculate the total amount.
  - Update the available seats.
  - Update the booking details.
  - Display the booking confirmation.

**Option 3: Check Booking Summary**

Display:

- Selected movie.
- Number of tickets booked.
- Total booking amount.
- Remaining available seats.

**Option 4: Cancel Booking**

- Ask the user which movie booking they want to cancel.
- Ask how many tickets they want to cancel.
- Do not allow cancellation if the user has no booking.
- Do not allow cancelling more tickets than they booked.
- Update the available seats and total booking amount accordingly.

**Option 5: Exit**

Display a thank-you message and terminate the program using `break`.

## **5. Additional Challenges**

After completing the basic project, try these:

1. Allow a maximum of 5 booking attempts per execution.
2. If the user enters an invalid movie choice, use `continue` to restart the loop.
3. Give a 10% discount when booking 5 or more tickets in a single transaction.
4. Prevent users from booking more than 10 tickets in one transaction.
5. Display the total number of successful bookings before exiting.

## **6. Sample Output**

```plaintext
====================================
       MOVIE TICKET BOOKING
====================================

1. View Movies
2. Book Tickets
3. Check Booking Summary
4. Cancel Booking
5. Exit

Enter your choice: 2

Select a Movie:
1. Pushpa 2
2. Kalki 2898 AD
3. Devara

Enter movie choice: 1

Enter number of tickets: 3

Booking Successful!

Movie: Pushpa 2
Tickets: 3
Total Amount: ₹600

Enter your choice: 5

Thank you for using our booking system!
```

## **7. Restrictions**

Beginner-friendly

- Do not use lists, tuples, dictionaries, or sets.
- Do not use functions or classes.
- Do not use file handling.
- Do not use exception handling.
- Use only basic variables, arithmetic, conditional statements, and loops.

**Learning objective:** Practice controlling program execution using `while`, `break`, and `continue` while building a realistic menu-driven application.