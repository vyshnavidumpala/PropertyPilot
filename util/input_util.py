class InputUtil:

    @staticmethod
    def get_non_empty_input(message):
        while True:
            value = input(message).strip()

            if value:
                return value

            print("Input cannot be empty. Please try again.")

    @staticmethod
    def get_positive_number(message):
        while True:
            value = input(message).strip()

            try:
                number = float(value)

                if number > 0:
                    return number

                print("Please enter a number greater than 0.")

            except ValueError:
                print("Please enter a valid number.")