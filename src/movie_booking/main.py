from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    customer = Customer("John Ham", 25)
    bookTicket = BookingSystem()
    movie = Movie("The Matrix", 2)

    customer2 = Customer("John Pam", 25)
    bookTicket2 = BookingSystem()
    movie2 = Movie("The Matrix", 5)

    result = bookTicket.book_ticket(customer, movie, 2)
    print(f"This is your movie ticket: {result} ")

    result2 = bookTicket2.book_ticket(customer2, movie2, 6)
    print(f"This is your movie ticket: {result2}")