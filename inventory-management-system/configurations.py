from tabulate import tabulate

def show_data(data):

    if data:

        table = tabulate(
            data,
            headers= ["product_id", "name", "category", "price", "quantity"],
            tablefmt="grid"
        )

        print("\n",table,"\n" )

    else:

        print("no data found")


def get_int_number(prompt):

    while True:
        
        try:

            number =  int(input(prompt))

            if number >= 0:
                return number

            print("Number cannot be negative")

        except:

            print("Invalid Entry")


def get_float_number(prompt):

    while True:
        
        try:

            number = float(input(prompt))
            
            if number >= 0:
                return number

            print("Number cannot be negative")
            
        except:

            print("Invalid Entry")


