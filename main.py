# importing the module
import sys

# this function will be the first to run as soon as the main function executes
def initial_phonebook():
    rows, cols = int(input("please enter initial number of contacts: ")), 5

    # we are collecting the initial number of contacts the user wants to have in the
    # phonebook already. user may also enter 0 if he dosen't wish to enter any.
    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("\nEnter contact %d details in the following order(ONLY):" % (i+1))
        print("NOTE: + indicates mandatory fields")

        print("..........................................................")
        temp = []
        for j in range(cols):
        # we have taken the conditions for values of j only for the personalised fields
        # such as name, number, e-mail id, dob, category etc
            if j == 0:
                temp.append(str(input("Enter name*: ")))
                # we need to check if the user has left the name empty as it mentioned that
                # name & number are mandatory fields
                # so implement a condition to check as below.
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit("Name is a mandatory  field. Process exiting due to blank field...")
                    # This will exit the process if a blank field is encountered.
            if j == 1:
                temp.append(int(input("Enter number*: ")))
                # we do not need to check if user has entered the number because int automatically
                # takes care of it. int value cannot accept a blank as that counts as a string
                # so process automatically exits without us using the sys package.
            if j == 2:
                temp.append(str(input("Enter e-mail address: ")))
                # Even if this field is left as blank, none will take the blank's place
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None

            if j == 3:
                temp.append(str(input("Enter Date Of Birth(dd/mm/yy): ")))
                # Whatever format the user enters dob in, it won't make a difference to the compiler
                # only while searching the user will have to enter query exactly the same as always
                # he entered during the input so as to ensure accurate searches
                if temp[j] == '' or temp[j] == ' ':
                # Even if this field is left as blank, none will take the blank's space
                    temp[j] = None
            if j == 4:
                temp.append(
                    str(input("Enter category(Family/Friends/Work/Others): ")))
                # Even If This Field is left as blank, none will take the blanks space
                if temp[j] == "" or temp[j] == ' ':
                    temp[j] = None