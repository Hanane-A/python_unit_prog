def validate_isbn(isbn, length):
    if length == 10:
        if len(isbn) != 10:
            print("ISBN-10 code should be 10 digits long.")
            return
        if not isbn[:9].isdigit() or (isbn[9] not in "0123456789X"):
            print("Invalid character was found.")
            return
        main_digits = isbn[:9]
        given_check_digit = isbn[9]
        main_digits_list = [int(d) for d in main_digits]
        expected_check_digit = calculate_check_digit_10(main_digits_list)
    elif length == 13:
        if len(isbn) != 13:
            print("ISBN-13 code should be 13 digits long.")
            return
        if not isbn.isdigit():
            print("Invalid character was found.")
            return
        main_digits = isbn[:12]
        given_check_digit = isbn[12]
        main_digits_list = [int(d) for d in main_digits]
        expected_check_digit = calculate_check_digit_13(main_digits_list)
    else:
        print("Length should be 10 or 13.")
        return

    if given_check_digit == expected_check_digit:
        print("Valid ISBN Code.")
    else:
        print("Invalid ISBN Code.")

def calculate_check_digit_10(main_digits_list):
    digits_sum = sum(d * (10 - i) for i, d in enumerate(main_digits_list))
    result = 11 - digits_sum % 11
    if result == 11:
        return '0'
    elif result == 10:
        return 'X'
    else:
        return str(result)

def calculate_check_digit_13(main_digits_list):
    digits_sum = sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(main_digits_list))
    result = 10 - digits_sum % 10
    return '0' if result == 10 else str(result)

def main():
    try:
        user_input = input("Enter ISBN and length: ")
        values = user_input.split(',')
        if len(values) != 2:
            print("Enter comma-separated values.")
            return
        isbn = values[0]
        try:
            length = int(values[1])
        except ValueError:
            print("Length must be a number.")
            return
        validate_isbn(isbn, length)
    except Exception as e:
        print("An error occurred:", str(e))

main()
