import pytest
from drivers.booking_driver import BookingDriver

@pytest.fixture
def driver():
    return BookingDriver()

def test_successful_booking(driver):
    driver.create_movie("The Batman", 20) #given a movie has 20 seats
    driver.create_customer("John", 25) # and a customer is 25 years old
    driver.book_tickets(2) #when 2 ticktes are booked
    assert driver.booking_was_successful() #then booking succeeds
    assert driver.seats_remaining() == 18 #and 18 seats remain

def test_book_remaining_seats(driver):
    driver.create_movie("The Batman", 5) #given a movie has 5 seats
    driver.create_customer("John", 25) # and a customer is 25 years old
    driver.book_tickets(5) # when all 5 tickets are booked
    assert driver.booking_was_successful() #then booking succeeds
    assert driver.seats_remaining() == 0 #and 0 seats remain

def test_underage_customer_booking(driver):
    driver.create_movie("The Batman", 20) # given a movie has 20 seats
    driver.create_customer("Jane", 10) # and a customer is 10 years old
    driver.book_tickets(2) # when 2 tickets are booked
    assert driver.booking_was_unsuccessful() # then booking fails
    assert driver.rejection_message() == "Customer does not meet age requirement"
    assert driver.seats_remaining() == 20 # and 20 seats remain


def test_invalid_ticket_count(driver):
    driver.create_movie("The Batman", 3) # given a movie has 3 seats
    driver.create_customer("John", 25) # and a customer is 25 years old
    driver.book_tickets(0) # when 0 tickets are booked
    assert driver.booking_was_unsuccessful()  # then booking fails
    assert driver.rejection_message() == "Invalid ticket quantity"
    assert driver.seats_remaining() == 3 # and 3 seats remain

def test_insufficient_seats(driver):
    driver.create_movie("The Batman", 3) # given a movie has 3 seats
    driver.create_customer("John", 25) # and a customer is 25 years old
    driver.book_tickets(5)        # when 5 tickets are booked
    assert driver.booking_was_unsuccessful() # then booking fails
    assert driver.rejection_message() == "Not enough seats available"
    assert driver.seats_remaining() == 3 # and 3 seats remain

def test_sold_out_movie(driver):
    driver.create_movie("The Batman", 0) # given a movie is sold out
    driver.create_customer("John", 25) # and a customer is 25 years old
    driver.book_tickets(1)         # when trying to book 1 ticket
    assert driver.booking_was_unsuccessful() # then booking fails
    assert driver.rejection_message() == "Movie sold out"
    assert driver.seats_remaining() == 0 # and 0 seats remain
