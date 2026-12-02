# This program calculates the total cost of a holiday trip based on user input for flight destination, number of hotel nights, & car rental days
# Define a function to calculate the cost of the flight based on the city with parameter city_flight
def plane_cost(city_flight):
    if city_flight == "New York":
        flight_cost = 174
    else:
        flight_cost = 143
    # Return the flight cost based on the city
    return flight_cost

# Get user input for the city they will be flying to
city_flight = input("Enter the name of the city you will be flying to: ")

# Define a function to calculate the cost of the hotel based on the number of nights spent with parameter num_nights
def hotel_cost(num_nights):
    total_hotel_cost = 94 * num_nights
    # Return the total hotel cost based on the number of nights
    return total_hotel_cost

# Get user input for the number of nights they will be staying at a hotel
num_nights = int(input("Enter the number of nights you will be staying at a hotel: "))

# Define a function to calculate the cost of car rental based on the number of days rented with parameter rental_days
def car_rental(rental_days):
    total_rental_cost = 65 * rental_days
    # Return the total car rental cost based on the number of days
    return total_rental_cost

# Get user input for the number of days they will be hiring a car
rental_days = int(input("Enter the number of days for which you will be hiring a car: "))

# Define a function to calculate the total cost of the holiday based on the flight, hotel, and car rental costs
def holiday_cost(num_nights, city_flight, rental_days):
    total_cost = hotel_cost(num_nights) + plane_cost(city_flight) + car_rental(rental_days)
    # Return the total cost of the holiday trip
    return total_cost

# Print the total costs for the flight, hotel, car rental, and overall holiday trip
print(f"Your flight to {city_flight} costs ${plane_cost(city_flight)}.")
print(f"Your total hotel cost is ${hotel_cost(num_nights)}.")
print(f"Your total car rental cost is ${car_rental(rental_days)}.")
print(f"Your total holiday cost is ${holiday_cost(num_nights, city_flight, rental_days)}.")