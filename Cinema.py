import random

class Movies:

     # Class initializer

     def __init__(self, name, surname, age, money) -> None:
        self.name = name
        self.surname = surname
        self.age = age
        self.money = money
        if self.age > 35:
            self.email = self.name + self.surname + str(random.randint(1, 99)) + "@hotmail.co.uk"
        else:
            self.email = self.name + self.surname + str(random.randint(1, 99)) + "@gmail.com"
        self.capacity = random.randint(15, 40)
        self.movielist = {"Star Wars: The Last Jedi" : 1, "Star Wars: The Rise of Skywalker": 2, "Star Wars: Revenge of the Sith" : 3, "Star Wars: The Empire Strikes Back" : 4, "Avengers: Endgame" : 5}
        self.snack_stuff = {"popcorn": 4.85, "chocolate": 1.85, "crisps": 17.00, "haribos": 0.50, "percy pigs": 30.00}

        pass

    # shows a list of the movies available to watch

     def show_movies(self) -> None:
         print("Latest Movies:")
         print()
         for title in self.movielist.keys():
          print(title)

    # Checks to see if the movie input exists within the movie listings

     def check_movie_input(self):
         for movie in self.movielist.keys():
             if movie_choice == movie:
                 return True
         return False

    # Checks to see if the snack input exists within the snack listings

     def check_snack_input(self):
         for snack in self.snack_stuff.keys():
             if snack_choice == snack:
                 return True
         return False

    # allows you to buy a ticket, will apply a senior discount to the price if you are at least 60

     def buy_ticket(self):
         print("Verifying age...")
         ticket_cost = 10.00
         discount_cost = 0

         if self.age > 59:
             print()
             print("You are eligible for senior discount")
             print()
             discount_cost = ticket_cost * 0.25

         print()
         print("Purchasing ticket...")

         if self.money <= ticket_cost:
             print()
             print("Not enough funds for ticket purchase")
             print()
             return 0
         else:
             print()
             self.money -= round((ticket_cost - discount_cost), 2)
             print("Purchase successful!")
             print()
             return self.money

    # shows a list of snacks available using the snacks dictionary

     def show_snacks(self) -> None:
         for snack_title in self.snack_stuff.keys():
             print(snack_title, ": £", self.snack_stuff.get(snack_title), sep="")

    # allows you to buy a chosen snack

     def buy_snacks(self, snack):
             if self.money >= self.snack_stuff.get(snack):
                 self.money -= self.snack_stuff.get(snack)
                 self.money = round(self.money, 2)
                 print("Purchasing...")
                 print()
                 print("Purchase successful!")
                 print()
                 return self.money
             else:
                 print("Not enough funds for snack purchase")
             return 0

    # "prints" out a receipt by writing to file named "receipt.txt", every new receipt will overwrite the previous
    # I feel like this is a very inefficient way to do this lmao

     def print_receipt(self):
         with open("receipt.txt", "w", encoding="utf-8") as receipt_file:
             receipt_file.write("                ------PYTHON CINEMAS------\n"
                                "\n"
                                "\n"
                                "\n"
                                f"Name: {self.name} {self.surname}\n"
                                "\n"
                                f"Age: {self.age}\n"
                                "\n"
                                f"1 TICKET(S) FOR: {movie_choice} | TOTAL: £10.00\n"
                                "\n"
                                f"Balance after transaction: £{self.money}\n"
                                "\n"
                                f"------------------------------------------------------------------\n"
                                "\n"
                                f"Problems? Contact us at 0123456789, or at www.PythonCinemas.co.uk")



# inputting parameters for new object, will reject incorrect data type

new_firstname = input("Enter your first name: ")
new_surname = input("Enter your surname: ")
while True:
    try:
     new_age = int(input("Enter your age: "))
    except ValueError:
     print("Error: age input invalid")
    else:
        break

while True:
    try:
        new_money = float(input("Enter how much money you have : "))
    except ValueError:
        print("Error: money input invalid")
    else:
        break

# Makes new object and starts main loop

new_movies = Movies(new_firstname, new_surname, new_age, new_money)
ticket_bought = False
print("Welcome to Python Cinemas!")

# main loop allows options to be selected
# can only exit the loop once ticket has been purchased or user chooses to leave... please don't leave :(

while True:
    print()
    print("1: Buy Ticket | 2: Buy Snacks | 3: Show movie list | 4: Watch movie")
    print()
    choice = input()

    # for choosing to buy a ticket

    if choice == "1":
        if new_movies.age < 15:
            print("You are too young to buy this ticket")
        else:
            print("what are you here to see?")
            print()
            movie_choice = input()
            while True:
                if not new_movies.check_movie_input():
                    print("Movie unrecognised, please select a movie from the movie listings")
                    break
                else:
                    if new_movies.buy_ticket() != 0:
                        print("Your new balance is: £", str(new_movies.money), sep="")
                        print("Would you like a receipt? (yes/no)")
                        print()
                        yesno = input()
                        if yesno == "yes":
                            print("Printing receipt...")
                            print()
                            new_movies.print_receipt()
                            print("Receipt file printed!")
                            ticket_bought = True
                            break
                        elif yesno == "no":
                            print()
                            ticket_bought = True
                            break
                        else:
                            print("Invalid choice")
                    else:
                        break

   # Option to buy snacks

    elif choice == "2":
        print("what snack would you like? Here are our snack listings: ")
        print()
        new_movies.show_snacks()
        print()

        while True:
            snack_choice = input()
            if not new_movies.check_snack_input():
                print("Invalid choice, please select a snack from the snack listings")
            else:
                break

        while True:
            if new_movies.buy_snacks(snack_choice) != 0:
                print("Your new balance is: £", str(new_movies.money), sep="")
                print("Would you like a receipt? (yes/no)")
                print()
                yesno2 = input()
                if yesno2 == "yes":
                    print("too bad we don't do receipts for the snacks haha")
                elif yesno2 == "no":
                    print()
            else:
                break

    # Option to show latest movie listings

    elif choice == "3":
        new_movies.show_movies()

    # Option to see the movie and finish the program, doesn't work if no ticket has been bought

    elif choice == "4":
        if ticket_bought:
            print("Enjoy the movie! you are in screen " + str(random.randint(1, 12)), sep="")
            break
        else:
            print("You do not have a ticket")

    else:
        print("Invalid choice")