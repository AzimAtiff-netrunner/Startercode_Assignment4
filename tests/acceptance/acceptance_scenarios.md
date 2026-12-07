Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds
And 18 seats remain available

Scenario: Book all remaining seats
Given a movie has 5 seats
And a customer is 25 years old
When 5 tickets are booked 
Then booking succeeds
And 0 seats remain available

Scenario: Underage customer
Given a movie has 20 seats
And a customer is 12 years old
When 2 tickets are booked 
Then booking is rejected
And 20 seats remain available

Scenario: Invalid ticket quantity
Given a movie has 20 seats
And a customer is 25 years old 
When 0 tickets are booked 
Then booking is rejected
And 20 seats remain available

Scenario: Insufficient seats
Given a movie has 3 seats
And a customer is 25 years old 
When 5 tickets are booked 
Then booking is rejected 
And 3 seats remain available

Scenario: Sold out movie
Given a movie has 0 seats
And a customer is 25 years old 
When 1 ticket is booked 
Then booking is rejected 
And 0 seats remain available
