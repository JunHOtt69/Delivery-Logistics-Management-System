#GROUP
#TP081581, TP08618, TP080029
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

dividing_line = "".ljust(50, "=")
# Read User's Info
def read_user_info():
    users_info = []
    existing_usernames = []
    existing_emails = []

    try:
        with open("user_info.txt", "r") as user_info_file:
            lines = user_info_file.readlines()
            cus_num, driver_num, admin_num = lines[0:3]
            for info in lines[4:]:
                fields = [field.strip() for field in info.strip().split(",")]
                user_id, user_type, username, email, password, fav_colour = fields
                users_info.append({
                    "User ID": user_id,
                    "User Type": user_type,
                    "Username": username,
                    "Email": email,
                    "Password": password,
                    "Favourite Colour": fav_colour
                })
                existing_usernames.append(username)
                existing_emails.append(email)

            return users_info, existing_usernames, existing_emails, cus_num, driver_num, admin_num

    except Exception as e:
        print(f"Error reading file: {e}")

# Register
def write_user_file(file_name, customer_num, driver_num, admin_num, user_info):
    with open(file_name, "w") as file:
        file.write(f"{customer_num}\n")  # Write updated counter as the first line
        file.write(f"{driver_num}\n")
        file.write(f"{admin_num}\n")
        file.write(f"user_id, username, email, password, fav_colour\n")
        for info in user_info:
            file.write(", ".join(info) + "\n")

def write_driver_file(file_name, driver_info):
    with open(file_name, "a") as file:
        file.write(", ".join(driver_info) + "\n")

def write_driver_management_file(file_name, driver_id, address):
    with open(file_name, "a") as file:
        file.write(f"{driver_id}, None, {address}, None, None, None, None\n")

def input_info(existing_names, existing_emails):
    while True:
        username = input(">>> Enter your username: ").strip()
        if username.strip() in existing_names:
            print(f"Error: The username '{username}' is already taken. Please try a different one.")
            continue
        elif username:
            print(f"You entered [{username}] as your username.")
            break
        else:
            print("Username cannot be empty. Please enter a valid username.")

    while True:
        email = input(">>> Enter your Email: ").strip()

        if email.strip() in existing_emails:
            print(f"Error: The email '{email}' is already registered. Please try a different one.")
            continue
        elif email:
            print(f"You entered [{email}] as your Email.")
            break
        else:
            print("Email cannot be empty. Please enter a valid email.")

    while True:
        password = input(">>> Enter your password: ")
        if password.strip():
            print(f"You entered [{password}] as your password.")
            break
        else:
            print("Password cannot be empty. Please enter a valid password.")

    while True:
        fav_colour = input(">>> Enter your favourite colour: ")
        if fav_colour.strip():
            print(f"You entered [{fav_colour}] as your favourite colour.")
            break
        else:
            print("Favourite colour cannot be empty. Please enter a valid colour.")

    return username, email, password, fav_colour

def register():
    with open("user_info.txt", "r") as user_info_file:
        lines = user_info_file.readlines()
        customer_num = int(lines[0].strip())
        driver_num = int(lines[1].strip())
        admin_num = int(lines[2].strip())
        user_info = [line.strip().split(", ") for line in lines[4:]]
        existing_names = {record[2] for record in user_info}
        existing_emails = {record[3] for record in user_info}

        retry = 0

        while True:
            register_user = input(">>> Register as (Customer / Driver / Admin)? ('R' to return): ")
            register_user = register_user.lower().strip()

            print(f"You selected {register_user.capitalize()}")

            if register_user == "customer":
                user_type = "customer"
                username, email, password, fav_colour = input_info(existing_names, existing_emails)

                customer_num += 1
                customer_id = f"C{customer_num:03}"    # Format as "V" followed by 3-digit number

                # Add the new vehicle to the list
                new_customer = [customer_id, user_type, username, email, password, fav_colour]
                user_info.append(new_customer)

                # Write the updated data back to the file
                write_user_file("user_info.txt", customer_num, driver_num, admin_num, user_info)

                print(dividing_line)
                print("You have successfully registered as Customer! Please proceed to login now.")
                print(f"Your User ID: {customer_id}")
                quit()

            elif register_user == "driver":
                user_type = "driver"
                username, email, password, fav_colour = input_info(existing_names, existing_emails)

                while True:
                    print("Address:\n"
                          "1) Kuala Lumpur\n"
                          "2) Kuala Terengganu")
                    address_choice = input(">>> Choose your address: ").strip().lower()
                    if address_choice == "1":
                        address = "Kuala Lumpur"
                        print(f"You chose {address} as your address.")
                        break
                    elif address_choice == "2":
                        address = "Kuala Terengganu"
                        print(f"You chose {address} as your address.")
                        break
                    else:
                        print("Invalid input. Please enter a valid input.")

                while True:
                    driving_license = input(f">>> Please enter your driving license number: ")
                    if driving_license.strip():
                        print(f"You entered [{driving_license}] as your driving license number.")
                        break
                    else:
                        print("Driving license number cannot be empty. Please enter a valid number.")

                while True:
                    health = input(
                        ">>> Please enter your health report (diabetes / heart diseases / etc.. "
                        "['N' if none]): ").strip()
                    if health.strip():
                        print(f"You entered [{health}] as your health report.")
                        break
                    else:
                        print("Health report cannot be empty. Please enter a valid report.")

                availability = "Available"
                print("Your availability status has been set to Available. "
                      "You will now be assigned to make deliveries.")

                driver_num += 1
                driver_id = f"D{driver_num:03}"    # Format as "V" followed by 3-digit number

                # Add the new vehicle to the list
                new_driver = [driver_id, user_type, username, email, password, fav_colour]
                new_driver_info = [driver_id, address, driving_license, health, availability]
                user_info.append(new_driver)

                # Write the updated data back to the file
                write_user_file("user_info.txt", customer_num, driver_num, admin_num, user_info)
                write_driver_file("driver_info.txt", new_driver_info)
                write_driver_management_file("driver_management.txt", driver_id, address)

                print(dividing_line)
                print("You have successfully registered as Driver! Please proceed to login now.")
                print(f"Your User ID: {driver_id}")
                quit()

            elif register_user == "admin":
                with open("invite_code.txt","r") as invite_code_file:
                    valid_code = invite_code_file.readlines()

                while True:
                    if retry < 3:
                        invite_code = input("Please enter invite code: ").strip()
                        if invite_code in valid_code:
                            print(f"Access Granted! You may proceed to register now!")
                            user_type = "admin"
                            username, email, password, fav_colour = input_info(existing_names,
                                                                               existing_emails)

                            admin_num += 1
                            admin_id = f"A{admin_num:03}"  # Format as "V" followed by 3-digit number

                            # Add the new vehicle to the list
                            new_admin = [admin_id, user_type, username, email, password, fav_colour]
                            user_info.append(new_admin)

                            # Write the updated data back to the file
                            write_user_file("user_info.txt", customer_num, driver_num,
                                            admin_num, user_info)

                            print(dividing_line)
                            print("You have successfully registered as Admin! "
                                  "Please proceed to login now.")
                            print(f"Your User ID: {admin_id}")
                            quit()

                        else:
                            print("Access denied! You are not authorized to register as an admin.")
                            retry += 1
                            print(f"{3-retry} attempts remaining.")
                            continue
                    else:
                        print("Too many attempt. Please try again later! ")
                        quit()

            elif register_user == "r":
                print("\n...Returning to main menu.")
                break

            else:
                print("Invalid input. Please try again.")

# Login
def forget_password(fav_colour):
    error = 0
    while True:
        if error < 3:
            verify = input(">>> Please enter your favourite colour to verify your identity "
                           "(Press R to return.): ").strip()
            if verify == fav_colour:
                new_password = input(">>> Enter new password (Press R to return.): ").strip()
                if new_password.upper() == "R":
                    print("Change password canceled.")
                    return None

                elif new_password:
                    while True:
                        confirm = input(
                            f">>> Re-Enter new password to confirm "
                            f"(Press R to return to enter new password): ").strip()
                        if confirm == "R":
                            break

                        elif confirm == new_password:
                            return new_password

                        else:
                            print("Passwords do not match. Please try again.")
            elif verify.upper() == "R":
                print("Change password canceled.")
            else:
                error += 1
                print(f"Incorrect favourite colour. Please try again. ({3 - error} attempts left)")

        else:
            print("Too many attempts, please try again later.")
            quit()

def login():
    users_info, _, _, cus_num, driver_num, admin_num = read_user_info()
    error = 0

    print(f"**{"Welcome to login page 🔐":^30}**")

    while True:
        if error > 2:
            print("Too many attempts, please try again later.")
            quit()

        login_email = input(">>> Enter your Email ('R' to return to new user): ").strip()

        target_user = None
        if login_email.upper() == "R":
            print("Returning to new user.")
            return

        for user in users_info:
            if login_email == user["Email"]:
                target_user = user
                error = 0
                while True:
                    if error > 2:
                        print("Too many attempts, please try again later.")
                        quit()
                    else:
                        login_password = input(
                            ">>> Enter your password "
                            "('F' to forget password ✏️, 'R' to return to enter email): ").strip()

                        if login_password.upper() == "F":  # Forget Password
                            new_password = forget_password(target_user["Favourite Colour"])
                            if new_password:
                                target_user["Password"] = new_password
                                update_user_profile(users_info, cus_num, driver_num, admin_num)
                                print("...Redirect to login page.")
                            else:
                                print("Forget password canceled.")
                            continue

                        elif login_password.upper() == "R":
                            print("Returning to enter email...")
                            break

                        elif login_password == target_user["Password"]:  # Correct password
                            print(f"Logged in as {target_user["Username"]}!\n"
                                  f"...Directing to {target_user["User Type"]}'s dashboard!")

                            user_role = target_user["User Type"]

                            if user_role == "customer":
                                cus_db(target_user["User ID"])
                                pass
                            elif user_role == "driver":
                                driver_db(target_user["User ID"])

                            elif user_role == "admin":
                                admin_db(target_user["User ID"])
                            else:
                                print("Unknown role. Please contact support.")
                            break

                        else:  # Incorrect password
                            error += 1
                            print(f"Incorrect password. Please try again. "
                                  f"({3 - error} attempts left)")

        if target_user is None:
            error += 1
            print(f"Email not found. Please register or try again. ({3 - error} attempts left)")

# Edit Profile
def enter_new_name(existing_names):
    while True:
        new_name = input(">>> Enter new Username (Press R to return to view profile): ").strip()
        if new_name in existing_names:
            print(f"Error: The username '{new_name}' is already taken. Please try a different one.")
            continue

        elif new_name.upper() == "R":
            return None

        elif new_name:
            confirm = input(f"Confirm to change your username to {new_name}? "
                            f"(y/n): ").strip().lower()
            if confirm == "y":
                return new_name
            elif confirm == "n":
                return None
            else:
                print("Invalid choice.")
        else:
            print("Username cannot be blank. Please try again.")

def enter_new_email(existing_emails):
    while True:
        new_email = input(">>> Enter new email (Press R to return to view profile): ").strip()

        if new_email in existing_emails:
            print(f"Error: The email '{new_email}' is already taken. Please try a different one.")
            continue

        elif new_email.upper() == "R":
            return None

        elif new_email:
            confirm = input(f"Confirm to change your email to {new_email}? (y/n): ").strip().lower()
            if confirm == "y":
                return new_email
            elif confirm == "n":
                return None
            else:
                print("Invalid choice.")
        else:
            print("Email cannot be blank. Please try again.")

def enter_new_password(old_password):
    while True:
        user_old_password = input(">>> Enter old password "
                                  "(Press R to return to view profile): ").strip()
        if user_old_password.upper() == "R":
            return None
        elif user_old_password == old_password:
            while True:
                new_password = input(">>> Enter new password "
                                     "(Press R to return to view profile): ").strip()
                if new_password.upper() == "R":
                    return None

                elif new_password:
                    while True:
                        confirm = input(f">>> Re-Enter new password to confirm "
                                        f"(Press R to return to enter new password): ").strip()
                        if confirm.upper() == "R":
                            break
                        elif confirm == new_password:
                            return new_password
                        else:
                            print("Passwords do not match. Please try again.")

                else:
                    print("Password cannot be blank. Please try again.")
        else:
            print("Wrong password. Please try again.")

def enter_new_fav_colour():
    while True:
        new_fav_colour = input(">>> Enter new favourite colour "
                               "(Press R to return to view profile): ").strip()

        if new_fav_colour.upper() == "R":
            return None

        elif new_fav_colour:
            confirm = input(f"Confirm to change your favourite colour to {new_fav_colour}? "
                            f"(y/n): ").strip().lower()
            if confirm == "y":
                return new_fav_colour
            elif confirm == "n":
                return None
            else:
                print("Invalid choice.")
        else:
            print("Favourite Colour cannot be blank. Please try again.")

def update_user_profile(user_info, cus_num, driver_num, admin_num):
    try:
        with open("user_info.txt", "w") as file:
            file.write(f"{cus_num}"
                       f"{driver_num}"
                       f"{admin_num}")
            file.write("user_id, user_type, username, email, password, fav_colour\n")

            # Write existing deliveries
            for d in user_info:
                file.write(f"{d["User ID"]}, {d["User Type"]}, {d["Username"]}, "
                           f"{d["Email"]}, {d["Password"]}, {d["Favourite Colour"]}\n")
                file.truncate()

    except Exception as e:
        print(f"Error writing to delivery file: {e}")

def edit_user_profile(edit_user_id, updated_users_info=None):
    while True:
        if not updated_users_info:
            (users_info, existing_usernames, existing_emails,
             cus_num, driver_num, admin_num) = read_user_info()
            updated_users_info = None
        else:
            users_info = updated_users_info
            (_, existing_usernames, existing_emails, cus_num,
             driver_num, admin_num) = read_user_info()

        target_user = None
        for user in users_info:
            if edit_user_id == user["User ID"]:
                target_user = user
                break

        if target_user is None:
            print("Error: User not found.")
            break

        print(dividing_line)
        for idx, field in enumerate(target_user, start=-1):
            if field == "User ID":
                print(f"{field}: {target_user[field]}")
            elif field == "User Type":
                print(f"{field}: {target_user[field].capitalize()}")
            elif field == "Password":
                print(f"{idx}. {field:20}: {"".ljust(len(target_user[field]), "*")}")
            else:
                print(f"{idx}. {field:20}: {target_user[field]}")

        print(dividing_line)
        choice = input(">>> Enter a number of field to edit "
                       "(Press R to return to dashboard): ").strip().upper()

        if choice == "R":
            break

        elif choice == "1":
            new_name = enter_new_name(existing_usernames)
            if new_name:
                target_user["Username"] = new_name
                print("Username update successfully!")
                updated_users_info = users_info

            else:
                print("Username update canceled.")
                updated_users_info = users_info

            continue

        elif choice == "2":
            new_email = enter_new_email(existing_emails)
            if new_email:
                target_user["Email"] = new_email
                print("Email update successfully!")
                updated_users_info = users_info

            else:
                print("Email update canceled.")
                updated_users_info = users_info

            continue

        elif choice == "3":
            new_password = enter_new_password(target_user["Password"])
            if new_password:
                target_user["Password"] = new_password
                print("Password update successfully!")
                updated_users_info = users_info

            else:
                print("Password update canceled.")
                updated_users_info = users_info

            continue

        elif choice =="4":
            fav_color = enter_new_fav_colour()
            if fav_color:
                target_user["Favourite Colour"] = fav_color
                print("Favourite Colour update successfully!")
                updated_users_info = users_info

            else:
                print("Favourite Colour update canceled.")
                updated_users_info = users_info

            continue

        else:
            print("Invalid choice. Please try again.")

    update_user_profile(users_info, cus_num, driver_num, admin_num)


# Input Date and Time
def input_time():
    while True:
        # Prompt user to enter the time in "hh:mm a.m./p.m." format
        user_input = input(">>> Enter the time in the format hh:mm a.m./p.m.: ").strip().lower()

        # Split the time into parts (e.g., "10:30 a.m." becomes ["10:30", "a.m."])
        parts = user_input.split()
        if len(parts) != 2:  # Ensure the input has both time and period (a.m./p.m.)
            print("Invalid format! Please use the format hh:mm a.m./p.m.")
            continue

        time_part, period = parts

        # Check if period is valid
        if period not in ("a.m.", "p.m."):
            print("Invalid period! Use 'a.m.' or 'p.m.'")
            continue

        # Validate the time part
        if ":" not in time_part:  # Ensure time part contains a colon
            print("Invalid time format! Use hh:mm")
            continue

        hour_minute = time_part.split(":")
        if len(hour_minute) != 2:  # Ensure time part has both hours and minutes
            print("Invalid time format! Use hh:mm")
            continue

        hour, minute = hour_minute

        # Check if hours and minutes are digits
        if not (hour.isdigit() and minute.isdigit()):
            print("Hours and minutes must be numeric!")
            continue

        hour, minute = int(hour), int(minute)

        # Validate the range of hours and minutes
        if hour < 1 or hour > 12:
            print("Hour must be between 1 and 12!")
            continue
        if minute < 0 or minute >= 60:
            print("Minutes must be between 0 and 59!")
            continue

        # If all validations pass, return the time as a tuple
        return f"{hour:02}:{minute:02} {period}"

def input_date():
    while True:
        date_input = input(">>> Enter a date (yyyy-mm-dd): ").strip()
        if validate_date(date_input):
            return date_input
        else:
            print("Invalid date format. Please try again in yyyy-mm-dd format.")

def validate_date(date_string):
    # Ensure the format is yyyy-mm-dd
    if len(date_string) != 10 or date_string[4] != "-" or date_string[7] != "-":
        return False
    try:
        year, month, day = map(int, date_string.split("-"))
        # Check for valid ranges
        if year < 0 or month < 1 or month > 12 or day < 1 or day > 31:
            return False
        # Handle months with fewer than 31 days
        if month in [4, 6, 9, 11] and day > 30:  # April, June, September, November
            return False
        # Handle February (leap year check)
        if month == 2:
            if is_leap_year(year):
                if day > 29:
                    return False
            else:
                if day > 28:
                    return False
        return True
    except ValueError:  # Handles cases where splitting or converting fails
        return False

def is_leap_year(year):
    # Leap year logic: divisible by 4, but not 100 unless also divisible by 400
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# Dashboard
def cus_db(user_id):
    today_date = input_date()
    while True:
        alert_orders(user_id)
        print(dividing_line)
        print(f"Welcome {user_id} to Customer Dashboard! 🚀\n")
        print("1) Place an order\n"
              "2) Order management\n"
              "3) Payment management\n"
              "4) View profile\n"
              "5) Quit\n")
        while True:
            dashboard = input(">>> Enter a number to view the information: ")
            if dashboard.strip() == "1":
                create_new_order(user_id, today_date)
                break

            elif dashboard.strip() == "2":
                order_management(user_id, today_date)
                break

            elif dashboard.strip() == "3":
                payment_management(user_id)
                break

            elif dashboard.strip() == "4":
                edit_user_profile(user_id)
                break

            elif dashboard.strip() == "5":
                print("Thanks for using our service! Have a great day!")
                quit()

            else:
                print("Invalid input. Please try again.")
                continue

def driver_db(user_id):
    today_date = input_date()
    while True:
        drivers_status = read_driver_management_file()
        assigned = False
        driver_info = None
        print(dividing_line)
        print(f"Welcome {user_id} to Driver Dashboard! 🚀\n")

        for driver in drivers_status:
            if user_id == driver["driver_id"]:
                driver_info = driver
                if driver["vehicle_id"] != "None":
                    assigned = True
                break

        if assigned:
            print("You are assign to a delivery! "
                  "You can view delivery details through Delivery Details!\n"
                  "Please update your status through \'Update Status\'!\n")
            print(dividing_line)

        dashboard_options = ["Update Status", "Delivery Details", "View Profile", "Quit"]
        index = 1  # Start with 1 for consistent numbering

        for option in dashboard_options:
            if not assigned and (option == "Update Status" or option == "Delivery Details"):
                continue  # Skip Update Status for unassigned drivers
            print(f"{index}) {option}")
            index += 1

        while True:
            choice = input("\n>>> Select a field to view the information: ").strip()
            if not assigned:
                if choice == "1":
                    edit_user_profile(user_id)
                    break

                elif choice == "2":
                    print("Thanks for using our service! Have a great day!")
                    quit()

            else:
                if choice == "1":
                    print("Update Status selected")
                    update_status(driver_info, today_date)
                    break

                elif choice == "2":
                    driver_deliver_details(user_id, today_date)
                    break

                elif choice == "3":
                    edit_user_profile(user_id)
                    break

                elif choice == "4":
                    print("Thanks for using our service! Have a great day!")
                    quit()

                else:
                    print("Invalid choice. Please try again")

def admin_db(user_id):
    today_date = input_date()

    while True:
        check_maintenance(today_date)

        print(dividing_line)
        print(f"Welcome, {user_id}\n"
              "Which service would you like to access?\n"
              "1) Vehicle Management 🚚\n"
              "2) Driver Management 🧚\n"
              "3) Fuel Management ⛽\n"
              "4) View Reports 📜\n"
              "5) View Deliveries / Assign Order\n"
              "6) Manage Invite Code 🔢\n"
              "7) View Profile 🪪\n"
              "8) Quit\n")

        while True:
            choice = input(">>> Please select a field to view: ").lower()

            if choice == "1":
                vehicle_management(today_date)
                break

            elif choice == "2":
                driver_management()
                break

            elif choice == "3":
                fuel_management()
                break

            elif choice == "4":
                view_report(today_date)
                break

            elif choice == "5":
                view_deliveries(today_date)
                break

            elif choice == "6":
                manage_invite_code()
                break

            elif choice == "7":
                edit_user_profile(user_id)
                break

            elif choice == "8":
                print("Thanks for using our service! Have a great day!")
                quit()

            else:
                print("Invalid input! Please try again!")

# Customer Features
# Payment Related
def enter_pin_num():
    while True:
        pin_num = input(">>> Enter your 6-digit pin number "
                        "(Press R to cancel payment.): ").strip()
        if pin_num.upper() == "R":
            return None
        elif pin_num.isdigit() and len(pin_num) == 6:
            while True:
                confirm_pin_num = input(">>> Re-Enter your 6-digit pin number to confirm \n"
                                        "(Press R to return to enter account number): ").strip()
                if confirm_pin_num.upper() == "R":
                    break
                elif confirm_pin_num == pin_num:
                    return pin_num
                else:
                    print("6-digit pin do not match. Please try again.")
        else:
            print("Invalid 6-digit pin number. Please try again.")

def add_new_payment(user_id):
    while True:
        print(dividing_line)
        print("1. Credit / Debit Card\n2. DuitNow")
        new_payment_method = input(">>> Choose payment method\n(Press R to return): ").strip()

        if new_payment_method.upper() == "R":
            return None

        if new_payment_method not in ["1", "2"]:
            print("Invalid payment method")
            continue

        payment_methods = {
            "1": "Credit / Debit Card",
            "2": "DuitNow"
        }
        payment_method = payment_methods[new_payment_method]
        print(f"You selected {payment_method}.")

        while True:
            if payment_method == "Credit / Debit Card":
                account_num = input(
                    ">>> Enter your account number\n"
                    "(Press R to return to choose new payment method): ").strip()
                if account_num.upper() == "R":
                    break
                if not (account_num.isdigit() and len(account_num) == 16):
                    print("Invalid account number. Please try again.")
                    continue
                print(f"Your account number is XXXX-XXXX-XXXX-{account_num[-4:]}.")
            else:
                account_num = input(
                    ">>> Enter your phone number\n"
                    "(Press R to return to choose new payment method): (+6)").strip()
                if account_num.upper() == "R":
                    break
                if not (account_num.isdigit() and len(account_num) in [10, 11]):
                    print("Invalid account number. Please try again.")
                    continue
                print(
                    f"Your account number is "
                    f"+6{account_num[0:3]}-{''.ljust(len(account_num) - 7, 'X')}-{account_num[-4:]}.")

            pin_num = enter_pin_num()
            if pin_num is None:
                break
            return [user_id, payment_method, account_num, pin_num]

def remove_payment(payment_methods, all_payment_methods):
    if payment_methods == []:
        print("You do not have any saved payment method.")
        if input(">>> Press any key to return to Payment Management: "):
            print("...Returning to Payment Management")
            return

    while True:
        remove_payment = input(
            ">>> Enter the number of saved payment method to remove\n"
            "(Press R to return Vehicle Management.): ").strip()
        if remove_payment.upper() == "R":
            print("Returning to Payment Management...")
            return

        if not remove_payment.isdigit():
            print("Please enter a valid number.")
            continue

            # Convert to integer and adjust for 0-based indexing
        payment_index = int(remove_payment) - 1

        # Check if the index is valid
        if 0 <= payment_index < len(payment_methods):
            selected_payment = payment_methods[payment_index]
            while True:
                if selected_payment["payment_method"] == "Credit / Debit Card":
                    display_account = f"XXXX-XXXX-XXXX-{selected_payment['account_num'][-4:]}"
                else:
                    account_num = selected_payment['account_num']
                    display_account = f"+6{account_num[0:3]}-{''.ljust(len(account_num) - 7, 'X')}-{account_num[-4:]}"

                confirmation = input(f">>> Do you confirm to remove {display_account}? "
                                     f"(y/n): ").strip().lower()

                if confirmation == "y":
                    # Remove from both payment_methods and all_payment_methods
                    payment_methods.remove(selected_payment)
                    all_payment_methods.remove(selected_payment)
                    print(f"Payment method {display_account} has been removed.")

                    # Update the payment file
                    with open("payment_info.txt", "w") as file:
                        file.write("user_id,payment_method,account_num,pin_num\n")  # Write header
                        for payment in all_payment_methods:
                            payment_line = (f"{payment['user_id']},"
                                            f"{payment['payment_method']},"
                                            f"{payment['account_num']},"
                                            f"{payment['pin_num']}\n")
                            file.write(payment_line)
                    return

                elif confirmation == "n":
                    print("Remove payment canceled.")
                    return
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
        else:
            print(
                f"Payment method {remove_payment} not found.\n"
                f"Please enter a number between 1 and {len(payment_methods)}.")

def read_payment():
    all_payment_methods = []
    try:
        with open("payment_info.txt", "r") as payment_file:
            lines = payment_file.readlines()
            for line in lines[1:]:
                fields = [field.strip() for field in line.strip().split(",")]
                p_user_id, payment_method, account_num, pin_num = fields
                all_payment_methods.append({
                    "user_id": p_user_id,
                    "payment_method": payment_method,
                    "account_num": account_num,
                    "pin_num": pin_num
                })
    except Exception as e:
        print(f"Error reading file: {e}")
        return []
    return all_payment_methods

def add_payment_file(file_name, user_id, payment_method, account_num, pin_num):
    with open(file_name, "a") as file:
        payment = user_id, payment_method, account_num, pin_num
        file.write(", ".join(payment) + "\n")

def payment_management(user_id):
    all_payment_methods = read_payment()
    payment_methods = []
    for record in all_payment_methods:
        if record["user_id"] == user_id:
            payment_methods.append(record)
        else:
            pass

    while True:
        # Read payment data for each loop iteration to keep it updated
        all_payment_methods = read_payment()
        payment_methods = [record for record in all_payment_methods if record["user_id"] == user_id]

        print(dividing_line)
        print("Saved Payment Methods:")
        if payment_methods:
            for idx, field in enumerate(payment_methods, start=1):
                if field["payment_method"] == "Credit / Debit Card":
                    print(f"{idx:2}) {field['payment_method']:20}: "
                          f"XXXX-XXXX-XXXX-{field['account_num'][-4:]}")
                else:
                    print(
                        f"{idx:2}) "
                        f"{field['payment_method']:20}: "
                        f"+6{field['account_num'][0:3]}-{''.ljust(len(field['account_num']) - 7, 'X')}-{field['account_num'][-4:]}")
        else:
            print("No Saved Payment Methods!")

        print(dividing_line)
        print("1) Add new payment\n2) Delete payment method\n3) Return to customer dashboard")
        user_input = input(">>> Please select a field: ").strip()

        if user_input == "1":
            payment_info = add_new_payment(user_id)
            if payment_info:
                user_id, payment_method, account_num, pin_num = payment_info
                add_payment_file("payment_info.txt",
                                 user_id, payment_method, account_num, pin_num)
                print("Payment Method added successfully!")

        elif user_input == "2":
            remove_payment(payment_methods, all_payment_methods)

        elif user_input == "3":
            print("Redirecting to Customer Dashboard...")
            return

def checkout(user_id, delivery_fees):
    all_payment_methods = read_payment()
    saved_payment_method = []
    order_status = "Prepared to delivery"

    for record in all_payment_methods:
        if user_id == record["user_id"]:
            saved_payment_method.append(record)

    if not saved_payment_method:
        try:
            payment_info = add_new_payment(user_id)
            if not payment_info:
                print("!!!!!! Order has not pay yet. Shipment will not be done until order is paid. !!!!!\n"
                      "Please go to 'To Pay' to pay your unpaid order. ")
                return "To Pay"

            user_id, payment_method, account_num, pin_num = payment_info

            while True:
                choice = input(">>> Do you want to save your payment method? (y/n): ").strip().lower()
                if choice == "y":
                    if add_payment_file("payment_info.txt", user_id, payment_method, account_num, pin_num):
                        print("Payment Method added successfully!")
                    break
                elif choice == "n":
                    print("Payment Method will not be saved.")
                    break
                else:
                    print("Invalid input. Please try again!")

            if payment_method == "Credit / Debit Card":
                print(
                    f"RM{delivery_fees} is paid through Credit / Debit Card with account_number "
                    f"XXXX-XXXX-XXXX-{account_num[-4:]}")
            else:
                print(
                    f"RM{delivery_fees} is paid through {payment_method} with phone_number "
                    f"+6{account_num[0:3]}-{''.ljust(len(account_num) - 7, 'X')}-{account_num[-4:]}")
            return order_status
        except Exception as e:
            print(f"Error processing payment: {str(e)}")
            print("!!!!!! Order has not pay yet. Shipment will not be done until order is paid. !!!!!\n"
                  "Please go to 'To Pay' to pay your unpaid order. ")
            return "To Pay"

    else:
        try:
            print(dividing_line)
            print(f"Saved Payment Methods:")
            for idx, field in enumerate(saved_payment_method, start=1):
                if field["payment_method"] == "Credit / Debit Card":
                    print(f"{idx:2}) {field['payment_method']:20}: XXXX-XXXX-XXXX-{field['account_num'][-4:]}")
                else:
                    print(
                        f"{idx:2}) {field['payment_method']:20}: "
                        f"+6{field['account_num'][0:3]}-{''.ljust(len(field['account_num']) - 7, 'X')}-{field['account_num'][-4:]}")

            while True:
                checkout_num = input(
                    ">>> Enter the number of payment method to use (Press R to cancel payment.): ").strip()
                if checkout_num.upper() == "R":
                    print("Payment cancelled.")
                    print("!!!!!! Order has not pay yet. Shipment will not be done until order is paid. !!!!!\n"
                          "Please go to 'To Pay' to pay your unpaid order. ")
                    return "To Pay"

                if not checkout_num.isdigit():
                    print("Please enter a valid number.")
                    continue

                payment_index = int(checkout_num) - 1

                if 0 <= payment_index < len(saved_payment_method):
                    selected_payment = saved_payment_method[payment_index]
                    while True:
                        pin_num = enter_pin_num()
                        if not pin_num:
                            print("!!!!!! Order has not pay yet. Shipment will not be done until order is paid. !!!!!\n"
                                  "Please go to 'To Pay' to pay your unpaid order. ")
                            return "To Pay"

                        if pin_num == selected_payment["pin_num"]:
                            if selected_payment["payment_method"] == "Credit / Debit Card":
                                print(
                                    f"RM{delivery_fees} is paid through Credit / Debit Card with account_number "
                                    f"XXXX-XXXX-XXXX-{selected_payment['account_num'][-4:]}")
                            else:
                                print(
                                    f"RM{delivery_fees} is paid through {selected_payment['payment_method']} with "
                                    f"phone_number +6{selected_payment['account_num'][0:3]}-{''.ljust(len(selected_payment['account_num']) - 7, 'X')}-{selected_payment['account_num'][-4:]}")
                            return order_status
                        else:
                            print("Wrong 6-digit pin number! Please try again.")
                else:
                    print(f"Please enter a number between 1 and {len(saved_payment_method)}")
        except Exception as e:
            print(f"Error during checkout: {str(e)}")
            return "To Pay"

# Order Management
def write_order_file(file_name, order_num, orders):
    with open(file_name, "w") as file:
        file.write(f"{order_num}\n")  # Write updated counter as the first line
        file.write(
            f"order_id, user_id, pickup_address, current_location, "
            f"delivery_address, parcel_weight, delivery_fee, date, order_status\n")
        for order in orders:
            file.write(", ".join(map(str, order)) + "\n")  # Write order records

def order_management(user_id, today_date):
    while True:
        order_num, orders = read_orders("orders_info.txt")

        cus_orders = []

        for order in orders:
            if order["user_id"] == user_id:
                cus_orders.append(order)
            else:
                pass

        print(dividing_line)
        print("Order History:")
        if cus_orders != []:
            print(
                f"|{"Order ID":^10}|{"Pickup Address":^18}|{"Current Location":^18}|{"Delivery Address":^18}|"
                f"{"Parcel Weight":^15}|{"Delivery Fees":^15}|{"Date":^12}|{"Order Status":^20}|")

            for d in cus_orders:
                print(
                    f"|{d["order_id"]:^10}|{d["pickup_address"]:^18}|{d["current_location"]:^18}|"
                    f"{d["delivery_address"]:^18}|{d["parcel_weight"]:^15}|{d["delivery_fees"]:^15}|"
                    f"{d["date"]:^12}|{d["order_status"]:^20}|")
        else:
            print("You do not have any order. Try to place an order to view details of your order.")

        print(dividing_line)
        while True:
            print("1) Place New Order.\n"
                  "2) Pay an Order\n"
                  "3) Quit to Customer Dashboard.")
            choice = input(">>> Select a field: ").strip()

            if choice == "1":
                create_new_order(user_id, today_date)
                break

            if choice == "2":
                pay_order(user_id, cus_orders, order_num, orders)
                if input(">>> Press any key to return to Order Management: "):
                    break

            elif choice == "3":
                print("Returning to Customer Dashboard...")
                return

            else:
                print("Invalid field. Please try again.")

def alert_orders(user_id):
    """
    Alert function to check for unpaid orders and orders under delivery for a specific user.
    Should be called right after user login, before showing the customer dashboard.
    """
    try:
        # Get all orders using existing function
        order_num, orders = read_orders("orders_info.txt")

        # Filter orders for current user
        cus_orders = []
        for order in orders:
            if user_id == order["user_id"]:
                cus_orders.append(order)

        if not cus_orders:
            return  # No orders found for user

        # Separate orders by status
        unpaid_orders = []
        delivering_orders = []
        completed_orders = []

        for order in cus_orders:
            if order["order_status"] == "To Pay":
                unpaid_orders.append(order)
            elif order["order_status"] == "Under Delivery":
                delivering_orders.append(order)
            elif order["order_status"] == "Completed":
                completed_orders.append(order)

        # Print alerts if there are any orders to report
        if unpaid_orders or delivering_orders:
            print("\n" + "!" * 50)
            print("ALERTS:")

            # Alert for unpaid orders
            if unpaid_orders:
                print("\nYou have unpaid orders:")
                total_unpaid = 0
                for order in unpaid_orders:
                    print(f"Order {order['order_id']}: RM{order['delivery_fees']}")
                    total_unpaid += float(order['delivery_fees'])
                print(f"Total amount due: RM{total_unpaid:.2f}")

            # Alert for orders under delivery
            if delivering_orders:
                print("\nYou have orders being delivered:")
                for order in delivering_orders:
                    print(f"Order {order['order_id']}:")
                    print(f"Current Location: {order['current_location']}")
                    print(f"Delivery Address: {order['delivery_address']}")
            if completed_orders:
                print("\nYou have orders completed:")
                for order in completed_orders:
                    print(f"Order {order['order_id']}:")

            print("!" * 50 + "\n")

    except Exception as e:
        print(f"Error reading orders: {e}")

def pay_order(user_id, cus_orders, order_num, orders):
    to_pay_orders = [order for order in cus_orders if order["order_status"] == "To Pay"]

    if not to_pay_orders:
        print(dividing_line)
        print("No pending payments found.\n")
        return

    print(dividing_line)
    print("To pay orders:")
    for order in to_pay_orders:
        print(f"{order['order_id']:10} - RM{order['delivery_fees']}")

    while True:
        order_id = input("Enter the order id to pay (Press A to pay all orders, R to return): ").strip()

        if order_id.upper() == "R":
            return

        if order_id.upper() == "A":
            to_pay_amount = sum(float(order["delivery_fees"]) for order in to_pay_orders)
            order_status = checkout(user_id, f"{to_pay_amount:.2f}")

            if order_status == "To Pay":
                return

            try:
                orders_to_write = []
                for order in orders:
                    order_dict = order.copy()
                    if order["order_id"] in [o["order_id"] for o in to_pay_orders]:
                        order_dict["order_status"] = order_status
                    orders_to_write.append([
                        order_dict["order_id"],
                        order_dict["user_id"],
                        order_dict["pickup_address"],
                        order_dict["current_location"],
                        order_dict["delivery_address"],
                        order_dict["parcel_weight"],
                        order_dict["delivery_fees"],
                        order_dict["date"],
                        order_dict["order_status"]
                    ])

                write_order_file("orders_info.txt", order_num, orders_to_write)
                print("All pending orders have been paid successfully!")
                return
            except Exception as e:
                print(f"Error processing payment: {e}")
                return

        order_to_pay = next((order for order in to_pay_orders if order["order_id"] == order_id), None)

        if not order_to_pay:
            print(f"Order ID {order_id} not found or is already paid.")
            continue

        to_pay_amount = float(order_to_pay["delivery_fees"])
        order_status = checkout(user_id, f"{to_pay_amount:.2f}")

        if order_status == "To Pay":
            return

        try:
            orders_to_write = []
            for order in orders:
                order_dict = order.copy()
                if order["order_id"] == order_id:
                    order_dict["order_status"] = order_status
                orders_to_write.append([
                    order_dict["order_id"],
                    order_dict["user_id"],
                    order_dict["pickup_address"],
                    order_dict["current_location"],
                    order_dict["delivery_address"],
                    order_dict["parcel_weight"],
                    order_dict["delivery_fees"],
                    order_dict["date"],
                    order_dict["order_status"]
                ])

            write_order_file("orders_info.txt", order_num, orders_to_write)
            print(f"Order {order_id} has been paid successfully!")
            return
        except Exception as e:
            print(f"Error processing payment: {e}")
            return

def calculate_delivery_fee(distance, weight):
    price_rate = 0.01
    return distance * weight * price_rate

def find_all_paths(graph, start, end, path=None, visited=None):
    """Find all possible paths between start and end cities."""
    if path is None:
        path = []
    if visited is None:
        visited = set()

    path = path + [start]
    visited.add(start)

    paths = []
    if start == end:
        return [path]

    for next_city in graph.get(start, {}):
        if next_city not in visited:
            new_paths = find_all_paths(graph, next_city, end, path, visited.copy())
            for new_path in new_paths:
                paths.append(new_path)
    return paths

def calculate_path_distance(graph, path):
    """Calculate the total distance of a given path."""
    total_distance = 0
    for i in range(len(path) - 1):
        city1, city2 = path[i], path[i + 1]
        if city2 in graph.get(city1, {}):
            total_distance += graph[city1][city2]
        else:
            return None
    return total_distance

def find_best_route(graph, start, end):
    """Find the shortest path and distance between start and end cities."""
    all_paths = find_all_paths(graph, start, end)

    if not all_paths:
        return None, None

    paths_with_distances = []
    for path in all_paths:
        distance = calculate_path_distance(graph, path)
        if distance is not None:
            paths_with_distances.append((path, distance))

    if not paths_with_distances:
        return None, None

    # Find the shortest path
    best_path = None
    shortest_distance = float('inf')

    for path, distance in paths_with_distances:
        if distance < shortest_distance:
            shortest_distance = distance
            best_path = path

    return best_path, shortest_distance

def select_address(address_list, address_type, exclude_address=None):
    while True:
        print(f"\n{address_type.capitalize()} Address List:")
        for idx, address in enumerate(address_list, start=1):
            print(f"{idx}. {address}")
        print("Q. Quit to Customer Dashboard")

        address_choice = input(f"\n>>> Choose a {address_type} address "
                               f"(1-{len(address_list)}): ").strip()

        if address_choice.upper() == "Q":
            return None

        if not address_choice.isdigit() or not (1 <= int(address_choice) <= len(address_list)):
            print(f"Error: '{address_choice}' is not a valid option, please try again.")
            continue

        selected_address = address_list[int(address_choice) - 1]
        if exclude_address and selected_address == exclude_address:
            print(
                f"Error: {address_type.capitalize()} address cannot be the "
                f"same as the pickup address. Please try again.")
            continue

        return selected_address

def get_parcel_weight():
    while True:
        parcel_weight = input("\n>>> Enter the weight of the parcel (kg): ").strip()
        if not parcel_weight:
            print("Error: Weight cannot be empty. Please re-enter.")
            continue

        try:
            parcel_weight = float(parcel_weight)
            if parcel_weight <= 0:
                print("Error: Weight must be a positive number. Please try again.")
                continue
        except ValueError:
            print("Error: Please enter a valid number for the weight.")
            continue

        return parcel_weight

def create_new_order(user_id, today_date):
    try:
        # Read current orders
        with open("orders_info.txt", "r+") as orders_file:
            try:
                lines = orders_file.readlines()
                order_num = int(lines[0].strip())
                order_info = [line.strip().split(", ") for line in lines[2:]]
            except (IndexError, ValueError) as e:
                print(f"Error reading order file: {str(e)}")
                return

        address_list = (
            "Alor Setar", "Butterworth", "Ipoh", "Johor Bahru",
            "Kota Bahru", "Kuala Lumpur", "Kuala Perlis",
            "Kuala Terengganu", "Kuantan", "Melacca", "Seremban"
        )

        route_graph = {
            "Kuala Lumpur": {"Seremban": 64, "Ipoh": 209, "Kuantan": 242},
            "Seremban": {"Kuala Lumpur": 64, "Melacca": 81},
            "Melacca": {"Seremban": 64, "Johor Bahru": 220},
            "Johor Bahru": {"Melacca": 220},
            "Ipoh": {"Kuala Lumpur": 209, "Butterworth": 101},
            "Butterworth": {"Ipoh": 101, "Alor Setar": 101},
            "Alor Setar": {"Butterworth": 101, "Kuala Perlis": 42},
            "Kuala Perlis": {"Alor Setar": 42},
            "Kuantan": {"Kuala Lumpur": 242, "Kuala Terengganu": 208},
            "Kuala Terengganu": {"Kuantan": 208, "Kota Bahru": 164},
            "Kota Bahru": {"Kuala Terengganu": 164}
        }

        # Get addresses
        pickup_address = select_address(address_list, "pickup")
        if pickup_address is None:
            print("...Returning to Customer Dashboard")
            return

        delivery_address = select_address(address_list, "delivery", pickup_address)
        if delivery_address is None:
            print("...Returning to Customer Dashboard")
            return

        # Get parcel weight
        try:
            parcel_weight = get_parcel_weight()
            if parcel_weight is None:
                return
        except ValueError as e:
            print(f"Error with parcel weight: {str(e)}")
            return

        # Calculate route and fee
        try:
            best_path, distance = find_best_route(route_graph, pickup_address, delivery_address)
            if best_path is None:
                print(f"No valid route found between {pickup_address} and {delivery_address}")
                return
            delivery_fee = f"{calculate_delivery_fee(distance, parcel_weight):.2f}"
        except Exception as e:
            print(f"Error calculating route/fee: {str(e)}")
            return

        # Show order summary
        print("\nOrder Summary:")
        print(f"Pickup Address: {pickup_address}")
        print(f"Delivery Address: {delivery_address}")
        print(f"Weight: {parcel_weight} kg")
        print(f"Delivery Distance: {distance} km")
        print(f"Delivery Fee: {delivery_fee} RM")

        # Get confirmation
        confirmation = input("\nDo you confirm your order? (Y/N): ").strip().upper()
        if confirmation == "N":
            print("Order canceled.\nRecreating the order...")
            return create_new_order(user_id, today_date)
        elif confirmation != "Y":
            print("Invalid input. Order canceled.")
            return

        # Process order
        try:
            order_num += 1
            order_id = f"ORD{order_num:04}"
            current_location = pickup_address
            order_status = checkout(user_id, delivery_fee)

            new_order = [
                order_id, user_id, pickup_address, current_location,
                delivery_address, str(parcel_weight), delivery_fee,
                today_date, order_status
            ]
            order_info.append(new_order)

            # Save to file
            write_order_file("orders_info.txt", order_num, order_info)
            print("New order created successfully!")
            print(f"Your Order ID: {order_id}")
            return order_id
        except Exception as e:
            print(f"Error creating order: {str(e)}")
            return

    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return


# Driver Features
# Read Data
def read_delivery_info(delivery_id):
    if delivery_id == "None":
        return None

    delivery_num, deliveries = read_delivery_file()

    # Find the matching delivery
    for delivery in deliveries:
        if delivery["delivery_id"] == delivery_id:
            return delivery

    return None

def read_driver_management_file():
    drivers_status = []
    try:
        with open("driver_management.txt", "r") as file:
            lines = file.readlines()
            for info in lines[1:]:
                fields = [field.strip() for field in info.strip().split(",")]
                (driver_id, vehicle_id, current_location, trip_status,
                 route, last_update_time, assigned_delivery) = fields
                drivers_status.append({
                    "driver_id": driver_id,
                    "vehicle_id": vehicle_id,
                    "current_location": current_location,
                    "trip_status": trip_status,
                    "route": route,
                    "last_update_time": last_update_time,
                    "assigned_delivery": assigned_delivery
                })
        return drivers_status
    except Exception as e:
        print(f"Error reading driver file: {e}")
        return []

# View Delivery Details
def view_vehicle_performance(vehicle_id, today_date):
    with open("vehicle_info.txt", "r") as vehicle_info_file:
        lines = vehicle_info_file.readlines()
        vehicles_info = [line.strip().split(", ") for line in lines[2:]]

    with open("fuel_management.txt", "r") as fuel_management_file:
        lines = fuel_management_file.readlines()
        vehicles_fuel_record = [line.strip().split(", ") for line in lines[1:]]

    year_of_t_day = int(today_date[:4])
    month_of_t_day = int(today_date[5:7])
    if month_of_t_day == 1:
        p_year = year_of_t_day - 1
        p_month =  12
    else:
        p_year = year_of_t_day
        p_month = month_of_t_day - 1
    prev_month_str = f"{p_year}-{p_month:02d}"
    fuel_consumptions = []
    founded = False

    print(dividing_line)

    for vehicle in vehicles_info:
        (vehicle_id, vehicle_type, mileage, next_maintenance_mileage,
         last_maintenance_date, status, problem) = vehicle
        if vehicle_id == vehicle_id and not founded:
            formated_mileage = f"{int(mileage):,.2f} km"
            formated_next_maintenance_mileage = f"{int(next_maintenance_mileage):,.2f} km"
            print(f"Vehicle ID: {vehicle_id}")
            print(f"{"Vehicle Type":25}: {vehicle_type}\n"
                  f"{"Mileage":25}: {formated_mileage}\n"
                  f"{"Next Maintenance Mileage":25}: {formated_next_maintenance_mileage}\n"
                  f"{"Last Maintenance Date":25}: {last_maintenance_date}\n"
                  f"{"Vehicle Problem":25}: {problem}")
            break

    for fuel_record in vehicles_fuel_record:
        f_vehicle_id, vehicle_type, fuel_consumption, _, _, _, _, date = fuel_record

        if vehicle_id == f_vehicle_id and date.startswith(prev_month_str):
            fuel_consumptions.append(float(fuel_consumption))

    if fuel_consumptions:
        average = sum(fuel_consumptions) / len(fuel_consumptions)
        print(f"{"Average Fuel Consumption":25}: {average:.2f} ℓ")
    else:
        print(f"{"Average Fuel Consumption":25}: No fuel record found.")

def driver_deliver_details(user_id, today_date):
    selected_driver = None
    route_locations = locations()
    while True:
        drivers_status = read_driver_management_file()
        if not drivers_status:
            print("No record found in drivers_status")
        else:
            for driver in drivers_status:
                if user_id == driver["driver_id"]:
                    if driver["vehicle_id"] == "None":
                        print(f"You are not assign to any delivery!")
                        break
                    else:
                        selected_driver = driver
                        print(dividing_line)
                        print(f"You are assign to a delivery!\n"
                              f"Delivery Details:\n"
                              f"{"Vehicle ID":18}: {driver["vehicle_id"]}\n"
                              f"{"Current location":18}: {driver["current_location"]}\n"
                              f"{"Trip Status":18}: {driver["trip_status"]}\n"
                              f"{"Route to travel":18}: {driver["route"]}\n"
                              f"{"Last Update Time":18}: {driver["last_update_time"]}")

                        print()
                        print("Route Details:")

                        travel_location = []
                        current_pointer = []

                        # Build complete route (outbound + inbound)
                        for location in route_locations[driver["route"]]:
                            travel_location.append(location)
                            if location == route_locations[driver["route"]][-1]:
                                for r_location in route_locations[driver["route"]][-2::-1]:
                                    travel_location.append(r_location)

                        # Find current location index
                        for i, location in enumerate(travel_location):
                            if driver["current_location"] == location:
                                current_pointer.append(i)

                        # Display current location marker
                        if driver["trip_status"] != "None":
                            route_string = "-----".join(travel_location)
                            if driver["trip_status"] == "Outbound":
                                j = min(current_pointer)
                            else:  # Inbound
                                j = max(current_pointer) + 1

                            # Calculate position for current location marker
                            marker_position = 0
                            for i in range(j):
                                marker_position += len(travel_location[i]) + 5  # 5 for "-----"

                            # Calculate the center position of the current location
                            if j < len(travel_location):
                                marker_position -= len(travel_location[j - 1]) // 2

                            # Print current location marker with centered text and arrow
                            print(" " * (marker_position) + "Current Location")
                            print(" " * (marker_position + 6) + "⬇️")  # Add 6 for center of "Current Location"

                        # Display route
                        print("-----".join(travel_location))

                        # Calculate spacing for labels
                        total_length = len("-----".join(travel_location))
                        middle = total_length // 2

                        # Print route labels
                        print(f"Origin".ljust(middle - 10) +
                              f"Return Point".center(20) +
                              f"Terminus".rjust(middle - 10))

                    print()
                    print("1) Vehicle Performance Metrics\n"
                          "2) Return to Driver Dashboard")

                    while True:
                        choice = input(">>> Select a field to view the information: ").strip()
                        if choice == "1":
                            view_vehicle_performance(selected_driver["vehicle_id"], today_date)
                            break
                        elif choice == "2":
                            return
                        else:
                            print("Invalid choice. Please try again.")

            print()
            if input(">>> Press any keys to return to Driver Dashboard: ").strip():
                return

# Update Driver Status
def locations():
    route_locations = {
             "1": ["Kuala Lumpur", "Seremban", "Melacca", "Johor Bahru"],
             "2": ["Kuala Lumpur", "Ipoh", "Butterworth", "Alor Setar", "Kuala Perlis"],
             "3": ["Kuala Lumpur", "Kuantan", "Kuala Terengganu"],
             "4": ["Kuala Terengganu", "Kota Bahru"]
         }
    return route_locations

def update_turnaround_time(vehicle_id, route, time, date):
    """
    Update turnaround time information in turnaround_time.txt

    Args:
        vehicle_id: ID of the vehicle
        route: Route number
        time: Current time in hh:mm a.m./p.m. format
        date: Current date
    """
    try:
        # Ensure the file exists with header
        try:
            with open("turnaround_time.txt", "r") as file:
                lines = file.readlines()
        except FileNotFoundError:
            # Create new file with header if it doesn't exist
            with open("turnaround_time.txt", "w") as file:
                file.write("vehicle_id, route, departure_time, arrival_time, date\n")
            lines = ["vehicle_id, route, departure_time, arrival_time, date\n"]

        # Find existing record for this vehicle and date
        found = False
        new_lines = [lines[0]]  # Keep header

        for line in lines[1:]:
            if not line.strip():
                continue

            fields = line.strip().split(", ")
            if len(fields) >= 5:  # Ensure we have all fields
                current_vehicle_id = fields[0]
                current_date = fields[4]

                if current_vehicle_id == vehicle_id and current_date == date:
                    found = True
                    # If arrival_time is None, update it
                    if fields[3] == "None":
                        fields[3] = time
                    new_lines.append(", ".join(fields) + "\n")
                else:
                    new_lines.append(line)

        # If no record exists for this vehicle and date, create new record
        if not found:
            new_record = f"{vehicle_id}, {route}, {time}, None, {date}\n"
            new_lines.append(new_record)

        # Write all lines back to file
        with open("turnaround_time.txt", "w") as file:
            file.writelines(new_lines)

        return True

    except Exception as e:
        print(f"Error updating turnaround time: {e}")
        return False

def add_refuel_record(data):
    """
    Adds a refuel record to the vehicle_fuel_consumption.txt file.

    Args:
        data: Tuple containing (vehicle_id, fuel_volume, fuel_price, date)
    """
    try:
        vehicle_id, fuel_volume, fuel_price, date = data
        record_string = f"{vehicle_id}, {fuel_volume}, {fuel_price}, {date}\n"

        with open("vehicle_fuel_consumption.txt", "a") as file:
            file.write(record_string)
        return True

    except Exception as e:
        print(f"Error writing file: {e}")
        return False

def write_fuel_management(vehicle_id, distance_traveled, fuel_consumption, today_date):
    all_records = []
    try:
        with open("fuel_management.txt", "r") as file:
            lines = file.readlines()
            for line in lines[1:]:
                fields = [field.strip() for field in line.strip().split(",")]
                v_id, vehicle_type, f_consumption, d_traveled, route, loaded_weight, earning, date = fields
                if vehicle_id == v_id and today_date ==date:
                    all_records.append({
                        "vehicle_id": v_id,
                        "vehicle_type": vehicle_type,
                        "fuel_consumption": fuel_consumption,
                        "distance_traveled": distance_traveled,
                        "route": route,
                        "loaded_weight": loaded_weight,
                        "earning": earning,
                        "date": date
                    })
                else:
                    all_records.append({
                        "vehicle_id": v_id,
                        "vehicle_type": vehicle_type,
                        "fuel_consumption": f_consumption,
                        "distance_traveled": d_traveled,
                        "route": route,
                        "loaded_weight": loaded_weight,
                        "earning": earning,
                        "date": date
                    })


    except Exception as e:
        print(f"Error while reading file: {e}")
        return False


    try:
        with open("fuel_management.txt", "w") as file:
            file.write("vehicle_id, vehicle_type, fuel_consumption, distance_traveled, route, loaded_weight, earning, date\n")

            for d in all_records:
                file.write(f"{d["vehicle_id"]}, {d["vehicle_type"]}, {d["fuel_consumption"]}, {d["distance_traveled"]}, {d["route"]}, {d["loaded_weight"]}, {d["earning"]}, {d["date"]}\n")
    except Exception as e:
        print(f"Error writing file: {e}")
        return

def update_completed_order(current_location, driver_info):
    """
    Updates order statuses based on driver's current location.
    Orders are only marked as completed if they are "Under Delivery" and driver reaches delivery address.

    Args:
        current_location: The driver's current location
        driver_info: Dictionary containing driver's information including assigned delivery
    """
    # Get assigned delivery ID from driver info
    assigned_delivery = driver_info["assigned_delivery"]
    if assigned_delivery == "None":
        return

    # Get delivery information including order IDs
    delivery_info = read_delivery_info(assigned_delivery)
    if not delivery_info:
        return

    # Get list of order IDs from delivery
    order_ids = delivery_info["order_ids"]

    try:
        # Read orders file to check pickup and delivery addresses
        with open("orders_info.txt", "r") as file:
            lines = file.readlines()
            if len(lines) < 2:
                raise ValueError("Invalid file format")

            orders_to_update_delivery = []
            orders_to_update_pickup = []

            # Process each order
            for line in lines[2:]:  # Skip header lines
                order_info = [field.strip() for field in line.strip().split(",")]
                if not order_info:
                    continue

                order_id = order_info[0]
                if order_id in order_ids:
                    pickup_address = order_info[2]  # Assuming pickup address is at index 2
                    delivery_address = order_info[4]  # Assuming delivery address is at index 4
                    current_status = order_info[-1]  # Status is the last field

                    # Check pickup location
                    if current_location == pickup_address and current_status != "Under Delivery":
                        orders_to_update_pickup.append(order_id)

                    # Check delivery location - only update if order is "Under Delivery"
                    elif current_location == delivery_address and current_status == "Under Delivery":
                        orders_to_update_delivery.append(order_id)

            # Update orders with matching pickup address to "Under Delivery"
            if orders_to_update_pickup:
                update_order_status(orders_to_update_pickup, current_location, "Under Delivery")

            # Update orders with matching delivery address to "Completed"
            if orders_to_update_delivery:
                update_order_status(orders_to_update_delivery, current_location, "Completed")

    except Exception as e:
        print(f"Error processing orders: {e}")

def update_mileage_vehicle(vehicle_id, distance_traveled, problem):
    try:
        with open("vehicle_info.txt", "r") as vehicle_info_file:
            lines = vehicle_info_file.readlines()
            vehicle_num = lines[0].strip()
            updated_info = []

            for line in lines[2:]:
                vehicle_info = [field.strip() for field in line.strip().split(",")]
                if vehicle_info[0] == vehicle_id:
                    current_mileage = int(vehicle_info[2])
                    distance_to_add = int(distance_traveled)
                    vehicle_info[2] = str(current_mileage + distance_to_add)
                    vehicle_info[-1] = problem
                    print(f"Vehicle {vehicle_info[0]} mileage "
                          f"updated from {current_mileage} to {vehicle_info[2]}")

                # Add the order info (updated or not) to the list
                updated_info.append(", ".join(vehicle_info))

        with open("vehicle_info.txt", "w") as f:
            f.write(f"{vehicle_num}\n")
            f.write("vehicle_id, vehicle_type, mileage, next_maintenance_mileage, "
                    "last_maintenance_date, status, problem\n")
            f.write("\n".join(updated_info))
            f.truncate()
    except Exception as e:
        print(f"Error updating mileage: {e}")

def update_status(driver_info, today_date):
    route_locations = locations()
    i = 0
    for location in route_locations[driver_info["route"]]:
        if location == driver_info["current_location"]:
            break
        else:
            i += 1

    if (driver_info["current_location"] == route_locations[driver_info["route"]][0] and
            driver_info["trip_status"] == "None"):
        confirm = input(">>> Are you ready to start delivery journey? "
                        "(Press 'y' if yes): ").strip().lower()
        if confirm == "y":
            print("Please enter current time.")
            departure_time = input_time()
            update_turnaround_time(driver_info["vehicle_id"], driver_info["route"],
                                   departure_time, today_date)
            update_driver_management(driver_info["driver_id"], driver_info["vehicle_id"],
                                     driver_info["route"], driver_info["current_location"],
                                     "Outbound", departure_time)
            # Update orders at starting location
            update_completed_order(driver_info["current_location"], driver_info)
        else:
            print("Status Update Failed. Please try again.")
            return

    elif (driver_info["current_location"] == route_locations[driver_info["route"]][i] and
          driver_info["trip_status"] == "Outbound"):

        if route_locations[driver_info["route"]][i + 1] != route_locations[driver_info["route"]][-1]:
            confirm = input(f">>> Have you reached {route_locations[driver_info["route"]][i + 1]}? "
                            f"(Press 'y' if yes): ").strip().lower()
            if confirm == "y":
                print("Please enter current time.")
                update_time = input_time()
                next_location = route_locations[driver_info["route"]][i + 1]
                update_driver_management(driver_info["driver_id"], driver_info["vehicle_id"],
                                         driver_info["route"], next_location,
                                         "Outbound", update_time)
                # Update orders at new location
                update_completed_order(next_location, driver_info)
            else:
                print("Status Update Failed. Please try again.")
                return

        elif route_locations[driver_info["route"]][i + 1] == route_locations[driver_info["route"]][-1]:
            confirm = input(
                f">>> Have you reached {route_locations[driver_info["route"]][i + 1]}? "
                f"(Press 'y' if yes):").strip().lower()
            if confirm == "y":
                print("Please enter current time.")
                update_time = input_time()
                update_driver_management(driver_info["driver_id"], driver_info["vehicle_id"],
                                         driver_info["route"], route_locations[driver_info["route"]][i + 1],
                                         "Inbound", update_time)
                update_completed_order(driver_info["current_location"], driver_info)
                while True:
                    fuel_volume_i = input(">>> Please enter total fuel consume (in unit ℓ): ").strip()
                    fuel_price_i = input(">>> Please enter fuel cost: RM").strip()
                    if fuel_volume_i.isdigit() and fuel_price_i.isdigit():
                        refuel_record = driver_info["vehicle_id"], fuel_volume_i, fuel_price_i, today_date
                        add_refuel_record(refuel_record)
                        return
                    else:
                        print("Invalid input! Please try again.")
            else:
                print("Status Update Failed. Please try again.")
                return

    elif (driver_info["current_location"] == route_locations[driver_info["route"]][i] and
          driver_info["trip_status"] == "Inbound"):

        if route_locations[driver_info["route"]][i - 1] != route_locations[driver_info["route"]][0]:
            confirm = input(f">>> Have you reached {route_locations[driver_info["route"]][i - 1]}? "
                            f"(Press 'y' if yes): ").strip().lower()
            if confirm == "y":
                print("Please enter current time.")
                update_time = input_time()
                next_location = route_locations[driver_info["route"]][i - 1]
                update_driver_management(driver_info["driver_id"],
                                         driver_info["vehicle_id"], driver_info["route"],
                                         route_locations[driver_info["route"]][i - 1],
                                         "Inbound", update_time)
                update_completed_order(next_location, driver_info)
            else:
                print("Status Update Failed. Please try again.")
                return

        elif route_locations[driver_info["route"]][i - 1] == route_locations[driver_info["route"]][0]:
            confirm = input(
                f">>> Have you reached {route_locations[driver_info["route"]][i - 1]}? "
                f"(Press 'y' if yes): ").strip().lower()
            if confirm == "y":
                print("Please enter current time.")
                arrival_time = input_time()
                update_turnaround_time(driver_info["vehicle_id"], driver_info["route"], arrival_time, today_date)
                update_driver_management(driver_info["driver_id"], "None", "None",
                                         route_locations[driver_info["route"]][0])
                update_completed_order(driver_info["current_location"], driver_info)

                while True:
                    fuel_volume_o = 0
                    fuel_price_o = 0
                    fuel_volume_i = 0
                    fuel_price_i = 0
                    fuel_volume_i = input(">>> Please enter total fuel consume (in unit ℓ): ").strip()
                    fuel_price_i = input(">>> Please enter fuel cost: RM").strip()
                    with open("vehicle_fuel_consumption.txt", "r") as file:
                        lines = file.readlines()
                        for line in lines[1:]:
                            fields = [field.strip() for field in line.strip().split(",")]
                            f_vehicle_id, f_fuel_volume, f_cost, f_date = fields
                            if driver_info["vehicle_id"] == f_vehicle_id and today_date == f_date:
                                fuel_volume_o = f_fuel_volume
                                fuel_price_o = f_cost

                    if fuel_volume_i.isdigit() and fuel_price_i.isdigit():
                        refuel_record = driver_info["vehicle_id"], fuel_volume_i, fuel_price_i, today_date
                        add_refuel_record(refuel_record)
                        route_distance = {
                            "1": "730",
                            "2": "906",
                            "3": "692",
                            "4": "320"
                        }
                        distance_traveled = route_distance[driver_info["route"]]
                        fuel_consumption = f"{(int(distance_traveled) / (float(fuel_volume_o) + float(fuel_volume_i))):.2f}"
                        write_fuel_management(driver_info["vehicle_id"],
                                              distance_traveled, fuel_consumption, today_date)
                        break

                while True:
                    print(dividing_line)
                    problems = {
                        "1": {"Engine": "(e.g., unusual noise, loss of power, overheating)"},
                        "2": {"Transmission": "(e.g., slipping gears, rough shifting)"},
                        "3": {"Brakes": "(e.g., not sensitive, squeaking, grinding)"},
                        "4": {"Tires / Wheels": "(e.g., flat tire, low pressure, vibration)"},
                        "5": {"Steering / Suspension": "(e.g., pulling to one side, bumpy ride)"},
                        "6": {"Electrical": "(e.g., lights not working, battery issues)"},
                        "7": {"Other": "(for issues that don't fit into the above categories)"},
                        "8": {"None": None}
                    }

                    for idx in problems:
                        for problem in problems[idx]:
                            if idx == "8":
                                print(f"{idx}) {problem:22}")
                            else:
                                print(f"{idx}) {problem:22}: {problems[idx][problem]}")

                    choice = input(">>> Enter the number of vehicle problem: ")
                    if choice in problems:  # Simply check if the choice exists in our problems dictionary
                        problem_key = list(problems[choice].keys())[0]  # Get the problem name
                        update_mileage_vehicle(driver_info["vehicle_id"], distance_traveled, problem_key)
                        break  # Exit the loop after successful update
                    else:
                        print("Invalid input! Please try again.")

            else:
                print("Status Update Failed. Please try again.")
                return

def update_driver_management(driver_id, vehicle_id, route, current_location,
                             trip_status=None, last_update_time=None, assigned_delivery=None):
    drivers_status = read_driver_management_file()
    founded = False

    for line in drivers_status:
        if driver_id == line["driver_id"] and not founded:
            line["vehicle_id"] = vehicle_id
            line["current_location"] = current_location
            line["trip_status"] = trip_status
            line["last_update_time"] = last_update_time
            line["route"] = route
            line["assigned_delivery"] = assigned_delivery
            founded = True

    try:
        with open("driver_management.txt", "w") as file:
            file.write("driver_id, vehicle_id, current_location, trip_status, route, "
                       "last_update_time, assigned_delivery\n")
            for d in drivers_status:
                file.write(f"{d["driver_id"]}, {d["vehicle_id"]}, {d["current_location"]}, "
                           f"{d["trip_status"]}, {d["route"]}, {d["last_update_time"]}, "
                           f"{d["assigned_delivery"]}\n")

    except Exception as e:
        print(f"Error updating driver management: {e}")

# Admin Features
# Vehicle Management
# Function to write the updated counter and vehicle data back to the file
def write_vehicle_file(file_name, vehicle_num, vehicles):
    with open(file_name, "w") as file:
        file.write(f"{vehicle_num}\n")
        file.write(
            "vehicle_id, vehicle_type, mileage, next_maintenance_mileage, "
            "last_maintenance_date, status, problem\n")
        for vehicle in vehicles:
            file.write(", ".join(map(str, vehicle)) + "\n")

# Function to check for maintenance based on today's date
def check_maintenance(today_date):
    with open("vehicle_info.txt", "r") as vehicle_info_file:
        lines = vehicle_info_file.readlines()
        vehicle_num = int(lines[0].strip())
        vehicles_info = [line.strip().split(", ") for line in lines[2:]]

    scheduled_vehicle = []
    updated_vehicles_info = []

    # Read maintenance schedule
    with (open("maintenance_schedule.txt", "r") as maintenance_file):
        lines = maintenance_file.readlines()
        maintenance_info = [line.strip().split(", ") for line in lines[1:]]

        # Correctly populate scheduled vehicles
        for schedule in maintenance_info:
            vehicle_id = schedule[0]  # First element is vehicle ID
            scheduled_vehicle.append(vehicle_id)

        for vehicle in vehicles_info:
            (vehicle_id, vehicle_type, mileage, next_maintenance_mileage,
            last_maintenance_date, status, problem) = vehicle

            # Find if vehicle has maintenance scheduled for today
            today_maintenance = None
            for schedule in maintenance_info:
                if schedule[0] == vehicle_id and schedule[2] == today_date:
                    today_maintenance = schedule
                    break

            # Check if vehicle has maintenance today
            if today_maintenance:
                inspection_type = today_maintenance[1]
                last_maintenance_date = today_date
                status = "Under Maintenance"
                problem = "None"

                if inspection_type == "Routine Maintenance":
                    next_maintenance_mileage = float(next_maintenance_mileage) + 10000
                elif inspection_type == "Major Maintenance":
                    next_maintenance_mileage = float(next_maintenance_mileage) + 50000
                elif inspection_type == "Tire Inspection and Rotation":
                    next_maintenance_mileage = float(next_maintenance_mileage) + 10000
                else:
                    next_maintenance_mileage = float(next_maintenance_mileage) + 20000

                print(f"Vehicle {vehicle_id} is being serviced.")
                updated_vehicle = [vehicle_id, vehicle_type, mileage,
                                   str(next_maintenance_mileage),
                                   last_maintenance_date, status, problem]
                updated_vehicles_info.append(updated_vehicle)

            elif status == "Under Maintenance":
                # You might want to add logic here to determine if maintenance should be complete
                # For example, check against maintenance duration or end date
                status = "Available"
                print(f"Vehicle {vehicle_id} maintenance completed. Status updated to Available.")
                updated_vehicle = [vehicle_id, vehicle_type, mileage, str(next_maintenance_mileage),
                                   last_maintenance_date, status, problem]
                updated_vehicles_info.append(updated_vehicle)

            # Only alert if vehicle is not in maintenance schedule
            elif vehicle_id not in scheduled_vehicle and (
                    float(mileage) >= float(next_maintenance_mileage) or problem != "None"):
                if float(mileage) >= float(next_maintenance_mileage):
                    print(f"ALERT: Vehicle {vehicle_id} is overdue for maintenance! "
                          f"Current mileage: {mileage}km.")
                else:
                    print(f"ALERT: Vehicle {vehicle_id} needs maintenance immediately! "
                          f"Problem: {problem}.")
                updated_vehicles_info.append(vehicle)

            else:
                updated_vehicles_info.append(vehicle)

    write_vehicle_file("vehicle_info.txt", vehicle_num, updated_vehicles_info)

# Vehicle Maintenance
def find_vehicle(vehicles_info, input_id):
    # Check if Vehicle ID exists in the passed vehicle_info data
    vehicle_not_found = True
    for vehicle in vehicles_info:
        if input_id == vehicle[0]:
            vehicle_not_found = False
            break
    return vehicle_not_found

def view_maintenance_history(vehicles_info):
    while True:
        # Prompt for Vehicle ID
        history_vehicle_id = input(">>> Enter the Vehicle ID to view maintenance history "
                                   "(Press R to return): ").strip()
        if history_vehicle_id.upper() == "R":
            print("Returning to Admin Dashboard...")
            return

        vehicle_not_found = find_vehicle(vehicles_info, history_vehicle_id)
        if vehicle_not_found:
            print("Vehicle not found. Please try again.")
            continue

        # Retrieve and display maintenance history from maintenance_schedule.txt
        with open("maintenance_schedule.txt", "r") as schedule_file:
            schedule_info = schedule_file.readlines()

        maintenance_history = [line.strip() for line in schedule_info
                               if line.startswith(history_vehicle_id)]
        if maintenance_history:
            print(dividing_line)
            print("Maintenance History:")
            for record in maintenance_history:
                print(record)

            if input("\n>>> Press any key to return to Vehicle Management : "):
                print("Returning to Vehicle Management...\n")
                return

        else:
            print(f"{dividing_line}\n"
                  "No maintenance history found for this vehicle.\n")
            if input(">>> Press any key to return to Vehicle Management: "):
                print("Returning to Vehicle Management...\n")
                return

def plan_for_inspection(vehicles_info, today_date):
    while True:
        m_vehicle_id = input(">>> Enter the Vehicle ID to plan for inspection "
                             "(Press R to return to Admin Dashboard): ").strip()

        if m_vehicle_id.upper() == "R":
            print("Returning to Admin Dashboard...")
            return

        vehicle_not_found = find_vehicle(vehicles_info, m_vehicle_id)
        if vehicle_not_found:
            print("Vehicle not found. Please try again.")
            continue

        while True:
            print(dividing_line)
            print("Choose inspection type:\n"
                  "1) Routine Maintenance (Oil Changes, Fluid Checks, etc.)\n"
                  "2) Major Maintenance (Comprehensive Inspections, Replacements)\n"
                  "3) Tire Inspection and Rotation\n"
                  "4) Brake System Maintenance\n"
                  "5) Return to Vehicle ID input.")
            inspection_choice = input(">>> Enter your choice: ").strip()

            if inspection_choice == "5":
                break

            elif inspection_choice in ["1", "2", "3", "4"]:
                inspection_types = {
                    "1": "Routine Maintenance",
                    "2": "Major Maintenance",
                    "3": "Tire Inspection and Rotation",
                    "4": "Brake System Maintenance"
                }
                inspection_type = inspection_types[inspection_choice]
                break

            else:
                print("Invalid choice. Please try again.")

        if inspection_choice.upper() == "5":
            continue

        # Prompt for inspection date
        while True:
            print("Enter the inspection date (yyyy-mm-dd).")
            print("Press R to return to Plan for Inspection.")
            inspection_date = input(">>> Date: ").strip()
            if inspection_date.upper() == "R":
                break

            # Validate date format
            if validate_date(inspection_date):
                inspection_type = "None"
            # Check for conflicts in maintenance_schedule.txt
                with open("maintenance_schedule.txt", "r") as schedule_file:
                    lines = schedule_file.readlines()
                    schedule_info = lines[1:]

                for line in schedule_info:
                    record = line.strip().split(", ")
                    if (len(record) > 2 and record[0] == m_vehicle_id and
                            record[2] == inspection_date):
                        print("Conflict: Vehicle already has an inspection "
                              "scheduled for this date. Please try again.")
                        break
                    elif inspection_date < today_date:
                        print("Conflict: Past dates are not allowed. "
                              "Please select a date that is today or in the future. ")
                        break

                else:
                    # Save the inspection type and date
                    with open("maintenance_schedule.txt", "a") as schedule_file:
                        schedule_file.write(f"{m_vehicle_id}, {inspection_type}, "
                                            f"{inspection_date}\n")
                    print(f"Vehicle {m_vehicle_id} is scheduled for inspection at "
                          f"{inspection_date}.")
                    return
            else:
                print("Invalid date format. Please try again.")

def add_new_vehicle():
    while True:
        vehicle_type = input(">>> Please choose vehicle type "
                             "(Lorry / Van): ").strip().capitalize()

        if vehicle_type in ["Lorry", "Van"]:
            break
        else:
            print(f"{vehicle_type} is not in option. Please choose 'Lorry' or 'Van'!")

    while True:
        mileage = input(">>> Please enter the current mileage of the vehicle: ").strip()

        if mileage.isdigit():
            break
        else:
            print("Invalid input! Please try again.")

    while True:
        print("Please enter last maintenance date of the vehicle.")
        last_maintenance_date = input_date()
        break

    return vehicle_type, mileage, last_maintenance_date

def remove_vehicle(vehicles_info, vehicle_num):
    while True:
        remove_vehicle_id  = input(">>> Enter the Vehicle ID to remove "
                                   "(Press R to return Vehicle Management.): ").strip()
        vehicle_not_found = find_vehicle(vehicles_info, remove_vehicle_id)
        if remove_vehicle_id.upper() == "R":
            print("Returning to Vehicle Management...")
            return
        elif vehicle_not_found:
            print("Vehicle not found. Please try again.")
            continue

        while True:
            confirmation = input(f">>> Do you confirm to remove {remove_vehicle_id}? "
                                 f"(y/n): ").strip().lower()
            if confirmation == "y":
                for vehicle in vehicles_info:
                    if remove_vehicle_id == vehicle[0]:
                        vehicles_info.remove(vehicle)
                        print(f"Vehicle {remove_vehicle_id} has been removed.")
                        break
                    else:
                        pass
                break

            elif confirmation == "n":
                print("Remove vehicle canceled.")
                break

        write_vehicle_file("vehicle_info.txt", vehicle_num, vehicles_info)
        print("Vehicle information updated successfully.")
        return

def display_vehicle_data(vehicles_info):
    print(f"{dividing_line}\n"
          "Vehicle Details:")
    print(f"|{"Vehicle ID":^10}|{"Type":^8}|{"Mileage":^15}|"
          f"{"Next Maintenance Mileage":^25}|{"Last Maintenance Date":^23}|"
          f"{"Status":^20}|{"Problem":^20}|")
    for vehicle in vehicles_info:
        (vehicle_id, vehicle_type, mileage, next_maintenance_mileage,
         last_maintenance_date, status, problem) = vehicle
        formated_mileage = f"{float(mileage):,.2f} km"
        formated_next_maintenance_mileage = f"{float(next_maintenance_mileage):,.2f} km"
        print(f"|{vehicle_id:^10}|{vehicle_type:^8}|{formated_mileage:^15}|"
              f"{formated_next_maintenance_mileage:^25}|{last_maintenance_date:^23}|"
              f"{status:^20}|{problem:^20}|")

def vehicle_management(today_date):
    with open("vehicle_info.txt", "r") as vehicle_info_file:
        lines = vehicle_info_file.readlines()
        vehicle_num = int(lines[0].strip())
        vehicles_info = [line.strip().split(", ") for line in lines[2:]]

    while True:
        print("=============================\n"
              "1) View Maintenance History.\n"
              "2) Plan For Inspections.\n"
              "3) View Vehicle Details.\n"
              "4) Quit to Admin Dashboard.")
        choice = input(">>> Select a field: ").strip()

        if choice == "1":
            view_maintenance_history(vehicles_info)

        elif choice == "2":
            plan_for_inspection(vehicles_info, today_date)

        elif choice == "3":
            while True:
                display_vehicle_data(vehicles_info)
                print("=============================\n"
                      "1) Add New Vehicle.\n"
                      "2) Remove Vehicle.\n"
                      "3) Quit to Vehicle Management.")
                choice = input(">>> Select a field: ").strip()
                if choice == "1":
                    vehicle_type, mileage, last_maintenance_date = add_new_vehicle()
                    # Increment the counter and generate a new Vehicle_ID
                    vehicle_num += 1
                    vehicle_id = f"V{vehicle_num:03}"
                    availability = "Available"
                    next_maintenance_mileage = float(mileage) + 5000
                    problem = "None"

                    # Add the new vehicle to the list
                    new_vehicle = [vehicle_id, vehicle_type, str(mileage),
                                   str( next_maintenance_mileage), last_maintenance_date,
                                   availability, problem]
                    vehicles_info.append(new_vehicle)

                    # Write the updated data back to the file
                    write_vehicle_file("vehicle_info.txt", vehicle_num, vehicles_info)

                    print(f"Vehicle Registered Successfully: {vehicle_id}")
                elif choice == "2":
                    remove_vehicle(vehicles_info, vehicle_num)
                elif choice == "3":
                    print("Return to Vehicle Management...")
                    break

        elif choice == "4":
            print("Return to Admin Dashboard...")
            return

        else:
            print("Invalid input. Please try again.")

#driver management
def driver_management():
    with (open("driver_management.txt", "r") as driver_management_file):
        driver_status = driver_management_file.readlines()
        print(f"{dividing_line}\n"
              "Driver Status:")
        print(f"|{"Driver ID":^11}|{"Vehicle ID":^12}|{"Current Location":^20}|"
              f"{"Trip Status":^15}|{"Route":^7}|{"Last Update Time":^20}|{"Assigned Delivery":^20}|")

        for line in driver_status[1:]:
            (driver_id, vehicle_id, current_location, trip_status, route,
            last_update_time, assigned_delivery) =line.strip().split(", ")
            print(f"|{driver_id:^11}|{vehicle_id:^12}|{current_location:^20}|"
                  f"{trip_status:^15}|{route:^7}|{last_update_time:^20}|{assigned_delivery:^20}|")

    if input("\n>>> Press any key to return: "):
        print("Returning to dashboard...\n")
        return

#manage fuel consumption
def track_fuel_consumption(fuel_record):
    while True:
        track_vehicle_id = input(">>> Enter Vehicle ID to track consumption patterns: ")
        vehicle_not_found = True

        for line in fuel_record:
            (vehicle_id, vehicle_type, fuel_consumption, distance_traveled, route,
             loaded_weight, earning, date) = line.strip().split(", ")
            if track_vehicle_id == vehicle_id:
                if vehicle_not_found:
                    print(f"{dividing_line}\n"
                          f"Fuel Consumption History of Vehicle {vehicle_id}:")
                    print(f"|{"Vehicle ID":^10}|{"Vehicle Type":^15}|"
                          f"{"Fuel Consumption":^20}|{"Distance Traveled":^20}|"
                          f"{"Route":^8}|{"Loaded Weight":^15}|{"Earnings":^10}|"
                          f"{"Date":^15}|")
                    vehicle_not_found = False
                print(f"|{vehicle_id:^10}|{vehicle_type:^15}|{fuel_consumption:^20}|"
                      f"{distance_traveled + "km":^20}|{route:^8}|{loaded_weight + "kg":^15}|"
                      f"{"RM" + earning:^10}|{date:^15}|")

        if vehicle_not_found:
            print("Vehicle not found. Please try again.")
        else:
            break
    while True:
        goback = input(">>> Press any key to return to View Deliveries: ")
        if goback:
            return
        else:
            print("Invalid input. Please try again.")

def fuel_management():
    with open("fuel_management.txt", "r") as fuel_management_file:
        fuel_record = fuel_management_file.readlines()

    while True:
        unique_vehicle_id = set()
        print(f"{dividing_line}\n"
              "Latest Vehicles Fuel Consumption:")
        print(f"|{"Vehicle ID":^12}|{"Vehicle Type":^15}|{"Fuel Consumption":^20}|")
        for line in reversed(fuel_record[1:]): #read from bottom
            (vehicle_id, vehicle_type, fuel_consumption, distance_traveled, route,
             loaded_weight, earning, date) = line.strip().split( ", ")
            if vehicle_id in unique_vehicle_id:
                pass
            else:
                print(f"|{vehicle_id:^12}|{vehicle_type:^15}|{fuel_consumption:^20}|")
                unique_vehicle_id.add(vehicle_id)

        print("Choose next action:\n"
              "1) Track Vehicle Fuel Consumption \n"
              "2) Return to Admin Dashboard.")
        choice = input(">>> Enter your choice: ").strip()

        if choice == "1":
            track_fuel_consumption(fuel_record)

        if choice =="2":
            print("Returning to Admin Dashboard...")
            break

def manage_invite_code():
    while True:
        with open("invite_code.txt", "r") as invite_code_file:
            invite_code = invite_code_file.readlines()
            for code in invite_code:
                print(f"Invite Code = {code.strip()}")

            print("=============================\n"
                  "1) Create New Invite Code.\n"
                  "2) Quit to Admin Dashboard.")
            choice = input(">>> Select a field: ").strip()

            if choice == "1":
                new_invite_code = input(">>> Enter the new invite code with 10 digit: ").strip()
                if not new_invite_code.isdigit():
                    print("Input is not numeric. Please enter 10 digit.")
                    continue

                elif len(new_invite_code) != 10:
                    print("Please enter invite code with 10 digit long!")
                    continue

                else:
                    print(f"New invite code: {new_invite_code}")
                    while True:
                        if input(">>> Do you confirm the new invite code (y/n)?: ").strip().lower() == "y":
                            print("Invite code saved")
                            break
                        else:
                            break
            elif choice == "2":
                return

            else:
                print("Invalid input. Please try again.")

        with open("invite_code.txt", "w") as invite_code_file:
            invite_code_file.write(new_invite_code)

        return

#view report
def in_last_week(c_year, c_month, c_day, t_year, t_month, t_day):
    if c_year == t_year:
        if c_month == t_month + 1:
            if t_month in [4, 6, 9, 11]:  # April, June, September, November
                c_day += 30
            # Handle February (leap year check)
            if t_month == 2:
                if is_leap_year(t_year):
                    c_day += 29
                else:
                    c_day += 28
            if c_day - t_day <= 7:
                return True
            else:
                return False
        elif c_month == t_month:
            if c_day - t_day <= 7:
                return True
            else:
                return False
    if c_year == t_year + 1:
        if c_month == 1 and t_month == 12:
            c_day += 31
            if c_day - t_day <= 7:
                return True
            else:
                return False

def in_last_month(c_year, c_month, t_year, t_month):
    if c_year == t_year:
        if t_month == c_month - 1:  # last month
            return True
        else:
            return False
    elif c_year == t_year + 1:
        if c_month == 1 and t_month == 12:
            return True
        else:
            return False

def in_last_year(c_year, t_year):
    if c_year == t_year + 1:
        return True
    else:
        return False

def inventory_turnover_ratio(c_year, c_month, c_day):
    _, orders = read_orders("orders_info.txt")
    total_orders_week = []
    total_orders_month = []
    total_orders_year = []

    if c_month - 1 in [4, 6, 9, 11]:  # last month in (April, June, September, November)
        m_days = 30
    # Handle February (leap year check)
    elif c_month - 1 == 2:  # last month = February
        if is_leap_year(c_year):
            m_days = 29
        else:
            m_days = 28
    else:
        m_days = 31

    # Last 7 days profit and orders count
    for order in orders:
        order_year, order_month, order_day = map(int, order["date"].split("-"))
        if in_last_week(c_year, c_month, c_day, order_year, order_month, order_day):
            total_orders_week.append(float(order["delivery_fees"]))
        if in_last_month(c_year, c_month, order_year, order_month):
            total_orders_month.append(float(order["delivery_fees"]))
        if in_last_year(c_year, order_year):
            total_orders_year.append(float(order["delivery_fees"]))

    itr_week = (sum(total_orders_week) /
                (len(total_orders_week) / 7)) if total_orders_week else 0
    itr_month = (sum(total_orders_month) /
                 (len(total_orders_month) / m_days)) if total_orders_month else 0
    itr_year = (sum(total_orders_year) /
                (len(total_orders_year) / 365)) if total_orders_year else 0

    view_period = "Last 7 days"  # Initial view
    while True:
        print(dividing_line)
        periods = {
            "Last 7 days": [itr_week, len(total_orders_week)],
            "Last Month": [itr_month, len(total_orders_month)],
            "Last Year": [itr_year, len(total_orders_year)],
            "Return to view report": "break"
        }

        # Display current period's data
        current_data = periods[view_period]
        print(f"Inventory Turnover Ratio In {view_period}: {float(current_data[0]):,.2f}")
        print(f"Total order in {view_period}: {current_data[1]:,}\n")

        # Build menu options
        options = []
        i = 1
        for period in periods:
            if period != view_period and period != "Return to view report":
                print(f"{i}) {period}")
                options.append([i, period])
                i += 1
        print(f"{i}) Quit")
        print(dividing_line)

        choice = input(">>> Choose an option to view: ")
        if choice == str(i):  # Quit option
            break
        elif choice in [str(x) for x in range(1, i)]:
            view_period = options[int(choice) - 1][1]
            # Update view_period with the selected period
        else:
            print("Invalid option. Please try again!")
            continue


def fuel_toll_fees(c_year, c_month):
    _, deliveries = read_delivery_file()
    # Updated route_toll dictionary to handle all possible route formats
    route_toll = {
        "1": 66.5,
        "2": 80,
        "3": 153.4,
        "4": 0,
        "Route1": 66.5,  # Adding alternative route formats
        "Route2": 80,
        "Route3": 153.4,
        "Route4": 0
    }
    profit_month = []
    profit_year = []
    t_toll_fees_month = []
    t_toll_fees_year = []
    fuel_cost_m = 0
    fuel_cost_y = 0

    for delivery in deliveries:
        d_year, d_month, _ = map(int, delivery["date"].split("-"))
        route_key = delivery["route"].strip()  # Strip any whitespace

        # Handle route not found in dictionary
        if route_key not in route_toll:
            print(f"Warning: Unknown route '{route_key}' encountered. Using default toll fee of 0.")
            toll_fee = 0
        else:
            toll_fee = route_toll[route_key]

        if in_last_month(c_year, c_month, d_year, d_month):
            t_toll_fees_month.append(float(toll_fee))
            profit_month.append(float(delivery["profit"]))
        if in_last_year(c_year, d_year):
            t_toll_fees_year.append(float(toll_fee))
            profit_year.append(float(delivery["profit"]))

    # Read fuel consumption data
    try:
        with open("vehicle_fuel_consumption.txt", "r") as file:
            lines = file.readlines()
            for line in lines[1:]:  # Skip header
                fields = [field.strip() for field in line.strip().split(",")]
                if len(fields) == 4:  # Ensure we have all required fields
                    vehicle_id, fuel_volume, cost, date = fields
                    try:
                        f_year, f_month, _ = map(int, date.split("-"))
                        if in_last_month(c_year, c_month, f_year, f_month):
                            fuel_cost_m += float(cost)
                        elif in_last_year(c_year, f_year):
                            fuel_cost_y += float(cost)
                    except ValueError as e:
                        print(f"Warning: Invalid date format in fuel consumption record: {date}")
                        continue
                else:
                    print(f"Warning: Invalid record format in fuel consumption file: {line.strip()}")
                    continue
    except FileNotFoundError:
        print("Warning: vehicle_fuel_consumption.txt not found. Using 0 for fuel costs.")
    except Exception as e:
        print(f"Warning: Error reading fuel consumption file: {e}")

    return (t_toll_fees_month, t_toll_fees_year, fuel_cost_m, fuel_cost_y,
            profit_month, profit_year)


def average_transportation_cost(c_year, c_month):
    (t_toll_fees_month, t_toll_fees_year,
     fuel_cost_m, fuel_cost_y, _, _) = fuel_toll_fees(c_year, c_month)

    periods = {
        "Last Month": [len(t_toll_fees_month), sum(t_toll_fees_month), fuel_cost_m],
        "Last Year": [len(t_toll_fees_year), sum(t_toll_fees_year), fuel_cost_y],
        "Return to view report": "break"
    }

    while True:
        print(dividing_line)
        # Display menu options first
        print("Choose a period to view:")
        options = []
        i = 1
        for period in periods:
            print(f"{i}) {period}")
            options.append([i, period])
            i += 1
        print(dividing_line)

        choice = input(">>> Choose an option to view: ")

        # Handle return to view report
        if choice == str(len(options)) and options[-1][1] == "Return to view report":
            return

        # Handle valid period selection
        if choice in [str(x) for x in range(1, len(options))]:
            view_period = options[int(choice) - 1][1]

            # Get cost inputs
            wages_cost, maintenance_cost = wages_maintenance_cost(view_period)
            if wages_cost is None or maintenance_cost is None:  # Handle invalid input
                continue

            # Calculate and display results
            period_data = periods[view_period]
            total_cost = period_data[1] + period_data[2] + wages_cost + maintenance_cost
            avg = total_cost / period_data[0] if period_data[0] > 0 else 0

            print(dividing_line)
            print(f"Average transportation cost in {view_period}: RM{avg:,.2f}")
            print(f"Total deliveries in {view_period}: {period_data[0]:,}")
            print()

        else:
            print("Invalid choice. Please select a valid option.")
            continue

def wages_maintenance_cost(view_period):
    print(dividing_line)
    try:
        while True:
            wages_cost = float(input(f">>> Enter driver wages in {view_period}: RM").strip())
            if wages_cost < 0:
                print("Error: Wages cost cannot be negative. Please enter a positive number.")
            else:
                break

            # Get maintenance cost with validation
        while True:
            maintenance_cost = float(input(f">>> Enter maintenance and repair cost in "
                                           f"{view_period}: RM").strip())
            if maintenance_cost < 0:
                print("Error: Maintenance cost cannot be negative. "
                      "Please enter a positive number.")
            else:
                break

        return wages_cost, maintenance_cost

    except ValueError:
        print("Invalid input. Please enter digit.")

def operating_ratio(c_year, c_month):
    (t_toll_fees_month, t_toll_fees_year, fuel_cost_m,
     fuel_cost_y, profit_month, profit_year) = fuel_toll_fees(c_year, c_month)

    # Sum up the profits before storing in periods dictionary
    periods = {
        "Last Month": [len(t_toll_fees_month), sum(t_toll_fees_month),
                       fuel_cost_m, sum(profit_month)],
        "Last Year": [len(t_toll_fees_year), sum(t_toll_fees_year),
                      fuel_cost_y, sum(profit_year)],
        "Return to view report": "break"
    }

    while True:  # Loop for "choice" input validation
        i = 1
        options = []
        for period in periods:
            print(f"{i}) {period}")
            options.append([i, period])
            i += 1
        print(dividing_line)
        choice = input(">>> Choose an option to view: ")

        if choice == str(i - 1):
            return

        elif choice in [str(x) for x in range(1, i)]:
            while True:
                view_period = options[int(choice) - 1][1]
                wages_cost, maintenance_cost = wages_maintenance_cost(view_period)

                # Get cost inputs
                vehicle_insurance = 0
                employee_wages = 0
                admin_cost = 0
                misc_cost = 0

                # Vehicle insurance
                while True:
                    try:
                        vehicle_insurance = float(input(f">>> Enter cost for vehicle insurance for {view_period}: RM"))
                        if vehicle_insurance < 0:
                            print("Cost cannot be negative. Please try again.")
                            continue
                        break
                    except ValueError:
                        print("Invalid input. Please enter a numeric value.")

                # Employee wages
                while True:
                    try:
                        employee_wages = float(input(f">>> Enter employees salaries for "
                                                     f"{view_period}: RM"))
                        if employee_wages < 0:
                            print("Cost cannot be negative. Please try again.")
                            continue
                        break
                    except ValueError:
                        print("Invalid input. Please enter a numeric value.")

                # Administrative costs
                while True:
                    try:
                        admin_cost = float(input(f">>> Enter administrative costs for "
                                                 f"{view_period}: RM"))
                        if admin_cost < 0:
                            print("Cost cannot be negative. Please try again.")
                            continue
                        break
                    except ValueError:
                        print("Invalid input. Please enter a numeric value.")

                # Miscellaneous costs
                while True:
                    try:
                        misc_cost = float(input(f">>> Enter any miscellaneous costs "
                                                f"(if any): RM"))
                        if misc_cost < 0:
                            print("Cost cannot be negative. Please try again.")
                            continue
                        break
                    except ValueError:
                        print("Invalid input. Please enter a numeric value.")

                period_data = periods[view_period]
                total_operating_expenses = (period_data[1] + period_data[2] +
                                            wages_cost + maintenance_cost +
                                         vehicle_insurance + employee_wages +
                                            admin_cost + misc_cost)

                revenue = period_data[3]  # This is now the sum of profits
                operating_ratio = (total_operating_expenses / revenue * 100) if revenue > 0 else 0.0

                print(dividing_line)
                print(f"Total Operating Expenses in {view_period}: RM{total_operating_expenses:,.2f}")
                print(f"Total Revenue in {view_period}: RM{revenue:,.2f}")
                print(f"Operating Ratio in {view_period}: {operating_ratio:.2f}%")

                # Display options for next action
                i = 1
                options = []
                for period in periods:
                    if period != view_period and period != "Return to view report":
                        print(f"{i}) {period}")
                        options.append([i, period])
                        i += 1
                print(f"{i}) Return to view report")
                print(dividing_line)
                choice = input(">>> Choose an option to view: ")

                if choice == str(i):  # Quit option
                    return

                elif choice in [str(x) for x in range(1, i)]:
                    view_period = options[int(choice) - 1][1]

                else:
                    print("Invalid option. Please try again!")
                    continue

        else:
            print("Invalid choice. Please choose again!")

def read_turnaround_time():
    record = []
    try:
        with open("turnaround_time.txt", "r") as file:
            lines = file.readlines()
            for line in lines[1:]:  # Skip header line
                fields = line.strip().split(", ")
                if len(fields) == 5:  # Make sure we have all fields
                    record.append({
                        "vehicle_id": fields[0],
                        "route": fields[1],
                        "departure_time": fields[2],
                        "arrival_time": fields[3],
                        "date": fields[4]
                    })
        return record  # Add this return statement
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def parse_time(time_str):
    """Convert time string with period (AM/PM) to minutes since midnight"""
    # Remove spaces and convert to uppercase
    time_str = time_str.strip().upper()

    time_part, period = time_str.split()
    hours, minutes = map(int, time_part.split(":"))

    # Convert to 24-hour format
    if period == "P.M." and hours != 12:
        hours += 12
    elif period == "A.M." and hours == 12:
        hours = 0

    return hours * 60 + minutes

def format_time(total_minutes):
    """Convert minutes to 'Xhr Ym' format"""
    hours = total_minutes // 60
    minutes = total_minutes % 60

    if hours == 0:
        return f"{minutes}m"
    elif minutes == 0:
        return f"{hours}hr"
    else:
        return f"{hours}hr {minutes}m"

def calculate_time_interval(start_time, end_time):
    """Calculate interval between two times"""
    try:
        start_minutes = parse_time(start_time)
        end_minutes = parse_time(end_time)

        # Handle case when end time is next day
        if end_minutes < start_minutes:
            end_minutes += 24 * 60

        return end_minutes - start_minutes

    except ValueError as e:
        return f"Error: {e}"

def avg_turnaround_time(c_year, c_month, c_day):
    turnaround_time_record = read_turnaround_time()
    t_t_week = []
    t_t_month = []
    t_t_year = []

    for record in turnaround_time_record:
        tt_year, tt_month, tt_day = record["date"].strip().split("-")
        if in_last_week(c_year, c_month, c_day, int(tt_year), int(tt_month), int(tt_day)):
            turnaround_time = calculate_time_interval(record["departure_time"],
                                                      record["arrival_time"])
            t_t_record = [turnaround_time, record["route"]]
            t_t_week.append(t_t_record)

        if in_last_month(c_year, c_month, int(tt_year), int(tt_month)):
            turnaround_time = calculate_time_interval(record["departure_time"],
                                                      record["arrival_time"])
            t_t_record = [turnaround_time, record["route"]]
            t_t_month.append(t_t_record)

        if in_last_year(c_year, int(tt_year)):
            turnaround_time = calculate_time_interval(record["departure_time"],
                                                      record["arrival_time"])
            t_t_record = [turnaround_time, record["route"]]
            t_t_year.append(t_t_record)

    view_period = "Last 7 days"  # Initial view period

    while True:
        print(dividing_line)
        turnaround_time_route = {
            "1": [0, 0],
            "2": [0, 0],
            "3": [0, 0],
            "4": [0, 0]
        }

        periods = {
            "Last 7 days": t_t_week,
            "Last Month": t_t_month,
            "Last Year": t_t_year,
            "Return to view report": "break"
        }

        # Process data for the current view_period
        current_data = periods[view_period]
        for record in current_data:  # Use the current period's data
            turnaround_time_route[record[1]][1] += record[0]
            turnaround_time_route[record[1]][0] += 1

        print(f"Average Turnaround Time for {view_period}:")  # Added period label
        for route in turnaround_time_route:
            count = turnaround_time_route[route][0]
            total = turnaround_time_route[route][1]
            avg_time = format_time(total / count) if count > 0 else "No data"
            print(f"Route {route}: {avg_time}")

        i = 1
        options = []
        for period in periods:
            if period != view_period and period != "Return to view report":
                print(f"{i}) {period}")
                options.append([i, period])
                i += 1
        print(f"{i}) Quit")
        print(dividing_line)

        choice = input(">>> Choose an option to view: ")
        if choice == str(i):  # Quit option
            break
        elif choice in [str(x) for x in range(1, i)]:
            view_period = options[int(choice) - 1][1]
        else:
            print("Invalid option. Please try again!")
            continue

def trip_log(c_year, c_month, c_day):
    logs = read_turnaround_time()

    logs_last_week = []
    logs_last_month = []
    logs_last_year = []

    for log in logs:
        l_year, l_month, l_day = log["date"].strip().split("-")
        if in_last_week(c_year, c_month, c_day, int(l_year), int(l_month), int(l_day)):
            logs_last_week.append(log)

        if in_last_month(c_year, c_month, int(l_year), int(l_month)):
            logs_last_month.append(log)

        if in_last_year(c_year, int(l_year)):
            logs_last_year.append(log)

    view_period = "Last 7 days"
    while True:
        print(dividing_line)
        periods = {
            "Last 7 days": logs_last_week,
            "Last Month": logs_last_month,
            "Last Year": logs_last_year,
            "Return to view report": "break"
        }
        print("Trip Log:")
        if periods[view_period]:
            print(f"|{"Vehicle ID":^12}|{"Route":^7}|{"Departure":^11}|"
                  f"{"Arrival":^13}|{"Date":^12}|")
            for log in periods[view_period]:
                print(
                    f"|{log["vehicle_id"]:^12}|{log["route"]:^7}|{log["departure_time"]:^11}|"
                    f"{log["arrival_time"]:^13}|{log["date"]:^12}|")
        else:
            print("No record found.")
        print()
        i = 1
        options = []
        for period in periods:
            if period != view_period and period != "Return to view report":
                print(f"{i}) {period}")
                options.append([i, period])
                i += 1
        print(f"{i}) Quit")
        print(dividing_line)

        choice = input(">>> Choose an option to view: ")
        if choice == str(i):  # Quit option
            break
        elif choice in [str(x) for x in range(1, i)]:
            view_period = options[int(choice) - 1][1]
        else:
            print("Invalid option. Please try again!")
            continue

def view_report(today_date):
    # with open vehicle_fuel_consumption
    c_year, c_month, c_day = map(int, today_date.split("-"))

    while True:
        print(dividing_line)
        print("1) Inventory Turnover Ratio\n"
              "2) Average Transportation Cost\n"
              "3) Operating Ratio\n"
              "4) Average Vehicle Turnaround Time\n"
              "5) Trip Log\n"
              "6) Return to dashboard")

        choice = input(">>> Please select a field to calculate: ").strip()
        print(dividing_line)
        if choice == "1":
            inventory_turnover_ratio(c_year, c_month, c_day)

        elif choice == "2":
            average_transportation_cost(c_year, c_month)

        elif choice == "3":
            operating_ratio(c_year, c_month)

        elif choice == "4":
            avg_turnaround_time(c_year, c_month, c_day)

        elif choice == "5":
            trip_log(c_year, c_month, c_day)

        elif choice == "6":
            return

        else:
            print("Invalid choice. Please try again.")

# Auto Sort Orders and Deliveries
def update_order_status(order_ids, current_location, status):
    """
    Update orders' status and current location in orders_info.txt

    Args:
        order_ids: List of order IDs to update
        current_location: New current location for the orders
        status: New status to set (e.g., "Completed", "Under Delivery", "Assigned to delivery")
    """
    try:
        # Read all lines from the file
        with open("orders_info.txt", "r") as file:
            lines = file.readlines()

        if len(lines) < 2:  # Check if file has at least header and column names
            raise ValueError("Invalid file format")

        order_num = lines[0].strip()
        header = lines[1].strip()
        updated_orders = []

        # Process each line after the header
        for line in lines[2:]:
            order_info = [field.strip() for field in line.strip().split(",")]
            if not order_info:  # Skip empty lines
                continue

            order_id = order_info[0]

            if order_id in order_ids:
                # Update current location
                order_info[3] = current_location

                # Update status based on conditions
                if status == "Completed":
                    if current_location == order_info[4]:  # delivery_address
                        order_info[-1] = status
                        print(f"Order {order_id} status updated to {status}")
                    else:
                        print(f"Order {order_id} location updated to {current_location}")
                else:
                    order_info[-1] = status
                    print(f"Order {order_id} status updated to {status}")

            updated_orders.append(", ".join(order_info))

        # Write back to file
        with open("orders_info.txt", "w") as file:
            file.write(f"{order_num}\n")
            file.write(f"{header}\n")
            if updated_orders:
                file.write("\n".join(updated_orders))

    except Exception as e:
        print(f"Error updating orders: {e}")

def read_orders(file_name):
    orders = []
    try:
        with (open(file_name, "r") as orders_info_file):
            lines = orders_info_file.readlines()

            if len(lines) < 2:  # Check if file has at least header and column names
                return 0, []

            order_num = int(lines[0].strip())

            for line in lines[2:]:  # Skip header and column names
                if not line.strip():  # Skip empty lines
                    continue

                fields = [field.strip() for field in line.strip().split(",")]
                if len(fields) != 9:  # Verify correct number of fields
                    print(f"Warning: Skipping malformed line: {line}")
                    continue

                (order_id, user_id, pickup_address, current_location, delivery_address,
                parcel_weight, delivery_fee, date, order_status) = fields

                orders.append({
                    "order_id": order_id,
                    "user_id": user_id,
                    "pickup_address": pickup_address,
                    "current_location": current_location,
                    "delivery_address": delivery_address,
                    "parcel_weight": parcel_weight,
                    "delivery_fees": delivery_fee,
                    "date": date,
                    "order_status": order_status
                })

    except FileNotFoundError:
        print(f"File {file_name} not found")
        return 0, []
    except Exception as e:
        print(f"Error reading file: {e}")
        return 0, []

    return order_num, orders

def state_hub_location():
    locations = {
        "Route1": ("Kuala Lumpur", "Seremban", "Melacca", "Johor Bahru"),
        "Route2": ("Kuala Lumpur", "Ipoh", "Butterworth", "Alor Setar", "Kuala Perlis"),
        "Route3": ("Kuala Lumpur", "Kuantan", "Kuala terengganu"),
        "Route4": ("Kuala Terengganu", "Kota Bahru")
    }
    return locations

def retrieve_orders(file_name):
    """
    Retrieve all orders that are not completed, pending payment, or already assigned
    """
    not_completed_order = []
    order_num, orders_info = read_orders(file_name)

    excluded_statuses = ["Completed", "To Pay", "Assigned to delivery", "Under Delivery"]

    for order in orders_info:
        if order["order_status"] not in excluded_statuses:
            not_completed_order.append(order)

    return order_num, not_completed_order

def read_delivery_file():
    """
    Read delivery information from delivery.txt

    Returns:
        tuple: (delivery_number, list_of_deliveries)
    """
    try:
        with (open("delivery.txt", "r") as delivery_file):
            lines = delivery_file.readlines()

            if len(lines) < 2:  # Check if file has at least header and column names
                return 0, []

            delivery_num = int(lines[0].strip())
            deliveries = []

            for line in lines[2:]:  # Skip header and column names
                if not line.strip():  # Skip empty lines
                    continue

                fields = line.strip().split(", ")
                if len(fields) < 8:  # Verify minimum number of fields
                    print(f"Warning: Skipping malformed line: {line}")
                    continue

                (delivery_id, order_ids_str, driver_id, vehicle_id, route,
                vehicle_load, profit, date) = fields[:8]

                # Convert string representation of order IDs list to actual list
                order_ids = order_ids_str.strip("[]").split()

                delivery = {
                    "delivery_id": delivery_id,
                    "order_ids": order_ids,
                    "driver_id": driver_id,
                    "vehicle_id": vehicle_id,
                    "route": route,
                    "vehicle_load": vehicle_load,
                    "profit": profit,
                    "date": date
                }
                deliveries.append(delivery)

        return delivery_num, deliveries

    except FileNotFoundError:
        # If file doesn't exist, return initial values
        print("Delivery file not found, creating new file...")
        try:
            with open("delivery.txt", "w") as file:
                file.write("0\n")
                file.write("delivery_id, order_ids, driver_id, vehicle_id, route, "
                           "vehicle_load, profit, date\n")
        except Exception as e:
            print(f"Error creating delivery file: {e}")
        return 0, []
    except Exception as e:
        print(f"Error reading delivery file: {e}")
        return 0, []

def init_routes():
    routes = {
        "gRoute1": [], "gRoute2": [], "gRoute3": [], "gRoute4": [],
        "rRoute1": [], "rRoute2": [], "rRoute3": [], "rRoute4": [],
        "uRoute1": set(), "uRoute2": set(), "uRoute3": set(), "uRoute4": set()
    }
    return routes

def check_order_id_in_routes(order_id, route_sets):
    return any(order_id in route_set for route_set in route_sets)

def append_to_route(routes, route_name, order_data):
    routes[route_name].append(order_data)
    return True

def append_to_u_route(routes, route_name, order_id):
    routes[route_name].add(order_id)
    return True

def process_order(routes, order_data):
    order_id = order_data["order_id"]

    try:
        pickup_address = order_data["pickup_address"]
        current_location = order_data["current_location"]
        delivery_address = order_data["delivery_address"]

        # Check if order is already processed
        if check_order_id_in_routes(order_id,[routes["uRoute1"],
                                              routes["uRoute2"], routes["uRoute3"],
                                              routes["uRoute4"]]):
            print(f"Order {order_id} already processed")
            return False

        # Define route destinations
        route1_destinations = ["Seremban", "Melacca", "Johor Bahru"]
        route2_destinations = ["Kuala Perlis", "Alor Setar", "Butterworth", "Ipoh"]
        route3_destinations = ["Kuantan"]
        route4_destinations = ["Kuala Terengganu", "Kota Bahru"]

        # Process orders starting from Kuala Lumpur
        if pickup_address == "Kuala Lumpur" or current_location == "Kuala Lumpur":
            if delivery_address in route1_destinations:
                return (append_to_route(routes, "gRoute1", order_data) and
                        append_to_u_route(routes, "uRoute1", order_id))
            elif delivery_address in route2_destinations:
                return (append_to_route(routes, "gRoute2", order_data) and
                        append_to_u_route(routes, "uRoute2", order_id))
            elif delivery_address in route3_destinations + route4_destinations:
                return (append_to_route(routes, "gRoute3", order_data) and
                        append_to_u_route(routes, "uRoute3", order_id))

        # Process Route 1 orders
        elif pickup_address in route1_destinations:
            if delivery_address in route1_destinations[route1_destinations.index(pickup_address) + 1:]:
                return (append_to_route(routes, "gRoute1", order_data) and
                        append_to_u_route(routes, "uRoute1", order_id))
            else:
                return (append_to_route(routes, "rRoute1", order_data) and
                        append_to_u_route(routes, "uRoute1", order_id))

        # Process Route 2 orders
        elif pickup_address in route2_destinations:
            if delivery_address in route2_destinations[route2_destinations.index(pickup_address) + 1:]:
                return (append_to_route(routes, "gRoute2", order_data) and
                        append_to_u_route(routes, "uRoute2", order_id))
            else:
                return (append_to_route(routes, "rRoute2", order_data) and
                        append_to_u_route(routes, "uRoute2", order_id))

        # Process Route 3 and 4 orders
        elif pickup_address in route3_destinations:
            if delivery_address in route4_destinations:
                return (append_to_route(routes, "gRoute4", order_data) and
                        append_to_u_route(routes, "uRoute4", order_id))
            else:
                return (append_to_route(routes, "rRoute3", order_data) and
                        append_to_u_route(routes, "uRoute3", order_id))

        elif pickup_address in route4_destinations:
            if delivery_address == "Kota Bahru" and pickup_address == "Kuala Terengganu":
                return (append_to_route(routes, "gRoute4", order_data) and
                        append_to_u_route(routes, "uRoute4", order_id))
            else:
                return (append_to_route(routes, "rRoute4", order_data) and
                        append_to_u_route(routes, "uRoute4", order_id))

        return False

    except Exception as e:
        print(f"Error processing order {order_id}: {e}")
        return False

def d_update_driver_management(driver_id, vehicle_id, route, current_location, trip_status=None, last_update_time=None,
                               assigned_delivery=None):
    """
    Update driver information in driver_management.txt
    Ensures all entries maintain 7 fields even when values are None
    """
    try:
        # Read current driver status
        with open("driver_management.txt", "r") as file:
            lines = file.readlines()
            header = lines[0]  # Save header

        # Create new drivers_status list with updates
        updated_lines = [header]  # Start with header
        driver_updated = False

        for line in lines[1:]:  # Skip header
            if not line.strip():
                continue

            fields = [field.strip() for field in line.strip().split(",")]

            # Always ensure 7 fields for every entry
            while len(fields) < 7:
                fields.append("None")

            if fields[0] == driver_id:
                # Update the driver's information
                new_fields = [
                    driver_id,
                    vehicle_id if vehicle_id else "None",
                    current_location,
                    trip_status if trip_status else "None",
                    route if route else "None",
                    last_update_time if last_update_time else "None",
                    assigned_delivery if assigned_delivery else "None"
                ]
                new_line = ", ".join(new_fields) + "\n"
                updated_lines.append(new_line)
                driver_updated = True
            else:
                # Keep existing line but ensure it has all 7 fields
                new_line = ", ".join(fields) + "\n"
                updated_lines.append(new_line)

        # If driver wasn't found, add new entry with all 7 fields
        if not driver_updated:
            new_fields = [
                driver_id,
                vehicle_id if vehicle_id else "None",
                current_location,
                trip_status if trip_status else "None",
                route if route else "None",
                last_update_time if last_update_time else "None",
                assigned_delivery if assigned_delivery else "None"
            ]
            new_line = ", ".join(new_fields) + "\n"
            updated_lines.append(new_line)

        # Write all lines back to file
        with open("driver_management.txt", "w") as file:
            file.writelines(updated_lines)

    except Exception as e:
        print(f"Error updating driver management: {e}")

def assign_driver(driver_location):
    """
    Assign a driver to a delivery
    """
    try:
        # Read driver info
        available_driver = None
        with open("driver_info.txt", "r") as file:
            lines = file.readlines()
            if len(lines) < 2:
                print("No drivers found in driver_info.txt")
                return False

            # Find available driver at the specified location
            for line in lines[1:]:
                if not line.strip():
                    continue

                driver_info = [field.strip() for field in line.strip().split(", ")]
                if len(driver_info) < 5:
                    continue

                driver_id, address, driving_license, health, availability = driver_info[:5]

                if availability == "Available" and address == driver_location:
                    available_driver = driver_id
                    # Update driver info immediately
                    updated_lines = [lines[0]]  # Keep header
                    for d_line in lines[1:]:
                        d_info = [field.strip() for field in d_line.strip().split(", ")]
                        if d_info[0] == driver_id:
                            d_info[4] = "Assigned"
                        updated_lines.append(", ".join(d_info) + "\n")

                    # Write updated driver info
                    with open("driver_info.txt", "w") as update_file:
                        update_file.writelines(updated_lines)
                    break

        if not available_driver:
            print(f"No available drivers found at {driver_location}")
            return False

        # Update driver management
        d_update_driver_management(
            driver_id=available_driver,
            vehicle_id="None",  # Will be updated when vehicle is assigned
            route="None",
            current_location=driver_location,
            trip_status="None",
            last_update_time="None"
        )

        return available_driver

    except Exception as e:
        print(f"Error assigning driver: {e}")
        return False

def assign_vehicle(current_route):
    """
    Assign a vehicle based on the route
    """
    try:
        with (open("vehicle_info.txt", "r") as file):
            lines = file.readlines()
            if len(lines) < 2:
                print("No vehicles found in vehicle_info.txt")
                return None, None

            vehicle_num = lines[0].strip()
            header = lines[1]
            updated_lines = [vehicle_num + "\n", header]

            selected_vehicle = None
            selected_type = None

            # Determine required vehicle type based on route
            required_type = "Van" if current_route == "4" else "Lorry"

            # Find available vehicle of correct type
            for line in lines[2:]:
                if not line.strip():
                    continue

                vehicle_info = [field.strip() for field in line.strip().split(", ")]
                if len(vehicle_info) < 7:
                    continue

                (vehicle_id, vehicle_type, mileage, next_maintenance,
                last_maintenance, status, problem) = vehicle_info

                if not selected_vehicle and vehicle_type == required_type and status == "Available":
                    selected_vehicle = vehicle_id
                    selected_type = vehicle_type
                    # Update status to Assigned
                    vehicle_info[5] = "Assigned"

                updated_lines.append(", ".join(vehicle_info) + "\n")

            # Write updates back to file
            if selected_vehicle:
                with open("vehicle_info.txt", "w") as update_file:
                    update_file.writelines(updated_lines)

            return selected_vehicle, selected_type

    except Exception as e:
        print(f"Error assigning vehicle: {e}")
        return None, None

def process_route_orders(orders, route_locations, is_going_route, vehicle_capacity):
    """
    Process orders for a route direction while respecting vehicle capacity
    Returns list of delivery batches, where each batch contains orders and their total weight
    """
    try:
        print("\n=== Debug: Starting process_route_orders ===")
        print(f"Number of orders to process: {len(orders)}")

        route_locs = list(route_locations)
        delivery_batches = []
        current_batch = {"orders": [], "weight": 0, "profit": 0}

        # Sort locations based on direction
        if not is_going_route:
            route_locs = route_locs[::-1]
            print("Debug: Processing return route")
        else:
            print("Debug: Processing going route")

        # Process each location in the route
        for i in range(len(route_locs) - 1):
            current_loc = route_locs[i]
            next_loc = route_locs[i + 1]

            print(f"\nDebug: Processing location {current_loc} -> {next_loc}")

            # Filter orders that start from current location
            current_orders = []
            for order in orders:
                if isinstance(order, dict) and order.get("pickup_address") == current_loc:
                    current_orders.append(order)
                    print(f"\nDebug: Order details:")
                    print(f"  Order ID: {order.get('order_id')}")
                    print(f"  Weight: {order.get('parcel_weight')}")
                    print(f"  Delivery Fee: {order.get('delivery_fees')}")  # Changed from delivery_fee to delivery_fees

            print(f"Debug: Found {len(current_orders)} orders at {current_loc}")

            # Try to add each order to current batch
            for order in current_orders:
                try:
                    order_weight = float(order.get("parcel_weight", 0))
                    # Convert delivery fee from string (e.g., "50.00") to float
                    delivery_fee_str = order.get("delivery_fees", "0.0")  # Changed from delivery_fee to delivery_fees
                    # Remove 'RM' prefix if present and convert to float
                    delivery_fee = float(delivery_fee_str.replace("RM", "").strip())

                    print(f"\nDebug: Processing order {order.get('order_id')}:")
                    print(f"  Order weight: {order_weight}")
                    print(f"  Delivery fee: {delivery_fee}")
                    print(f"  Current batch weight: {current_batch['weight']}")
                    print(f"  Current batch profit: {current_batch['profit']}")

                    # Check if adding this order would exceed vehicle capacity
                    if current_batch["weight"] + order_weight <= vehicle_capacity:
                        current_batch["orders"].append(order)
                        current_batch["weight"] += order_weight
                        current_batch["profit"] += delivery_fee
                        print(f"  Added to batch. New weight: {current_batch['weight']}")
                        print(f"  New profit: {current_batch['profit']}")
                    else:
                        # Start a new batch if this one is full
                        if current_batch["orders"]:
                            delivery_batches.append(current_batch)
                            current_batch = {
                                "orders": [order],
                                "weight": order_weight,
                                "profit": delivery_fee
                            }
                except (ValueError, TypeError, KeyError) as e:
                    print(f"Error processing order: {order}, Error: {e}")
                    continue

            # Only subtract weight for orders being delivered at next location
            delivered_weight = sum(
                float(order.get("parcel_weight", 0))
                for order in current_batch["orders"]
                if order.get("delivery_address") == next_loc
            )

            if delivered_weight > 0:
                current_batch["delivered_weight"] = delivered_weight
            print(f"\nDebug: After deliveries at {next_loc}:")
            print(f"  Delivered weight: {delivered_weight}")
            print(f"  Total batch weight: {current_batch['weight']}")

        # Add final batch if not empty
        if current_batch["orders"]:
            delivery_batches.append(current_batch)

        print("\nDebug: Final batches summary:")
        for i, batch in enumerate(delivery_batches):
            print(f"Batch {i + 1}:")
            print(f"  Number of orders: {len(batch['orders'])}")
            print(f"  Total weight: {batch['weight']}")
            print(f"  Total profit: {batch['profit']}")

        return delivery_batches

    except Exception as e:
        print(f"Error in process_route_orders: {e}")
        return []

def organize_deliveries(routes, locations, min_profit=0, max_vehicle_load=2400):
    """
    Organize deliveries as round-trips by iterating through nodes and managing vehicle capacity.
    Returns a list of delivery dictionaries containing all necessary delivery information.
    """
    deliveries = []
    print("\n=== Debug: Starting organize_deliveries ===")

    for route_num in range(1, 5):
        try:
            going_route = f"gRoute{route_num}"
            return_route = f"rRoute{route_num}"
            route_locations = locations[f"Route{route_num}"]

            print(f"\nDebug: Processing Route {route_num}")
            print(f"Going route orders: {len(routes[going_route])}")
            print(f"Return route orders: {len(routes[return_route])}")

            # Process going and return routes separately
            print("\nDebug: Processing going route batches...")
            going_batches = process_route_orders(routes[going_route],
                                                 route_locations, True, max_vehicle_load)

            print("\nDebug: Processing return route batches...")
            return_batches = process_route_orders(routes[return_route],
                                                  route_locations, False, max_vehicle_load)

            print(f"\nDebug: Route {route_num} batch summary:")
            print(f"Going batches created: {len(going_batches)}")
            print(f"Return batches created: {len(return_batches)}")

            max_batches = max(len(going_batches), len(return_batches))

            for i in range(max_batches):
                print(f"\nDebug: Processing batch combination {i + 1}")
                total_profit = 0
                going_orders = []
                return_orders = []
                going_load = 0
                return_load = 0

                if i < len(going_batches):
                    going_batch = going_batches[i]
                    going_orders = going_batch["orders"]
                    going_load = going_batch["weight"]
                    total_profit += going_batch["profit"]
                    print(f"Debug: Going batch - Load: {going_load}, Profit: {going_batch['profit']}")

                if i < len(return_batches):
                    return_batch = return_batches[i]
                    return_orders = return_batch["orders"]
                    return_load = return_batch["weight"]
                    total_profit += return_batch["profit"]
                    print(f"Debug: Return batch - Load: {return_load}, Profit: {return_batch['profit']}")

                print(f"Debug: Total profit for this combination: {total_profit}")

                if total_profit >= min_profit:
                    print("Debug: Batch combination meets minimum profit requirement")

                    # Get starting location for the route
                    start_location = route_locations[0]

                    # Assign driver and vehicle
                    selected_driver = assign_driver(start_location)
                    if not selected_driver:
                        print(f"Unable to assign driver for route {route_num}, batch {i + 1}")
                        continue

                    selected_vehicle, vehicle_type = assign_vehicle(str(route_num))
                    if not selected_vehicle or not vehicle_type:
                        print(f"Unable to assign vehicle for route {route_num}, batch {i + 1}")
                        continue

                    print(f"Debug: Assigned vehicle type: {vehicle_type}")

                    # Create delivery dictionary with the assigned driver and vehicle IDs
                    delivery = {
                        "going_orders": going_orders,
                        "return_orders": return_orders,
                        "going_load": str(going_load),
                        "return_load": str(return_load),
                        "total_profit": str(total_profit),
                        "route": f"Route{route_num}",
                        "driver_id": selected_driver,  # Use the assigned driver ID
                        "vehicle_id": selected_vehicle,  # Use the assigned vehicle ID
                        "vehicle_type": vehicle_type
                    }

                    # Add delivery to list
                    deliveries.append(delivery)

        except Exception as e:
            print(f"Error processing route {route_num}: {e}")
            continue

    return deliveries

def process_deliveries(delivery_num, existing_deliveries, routes, today_date, min_profit=0):
    locations = state_hub_location()
    new_deliveries = organize_deliveries(routes, locations, min_profit)

    if not new_deliveries:
        print("No new deliveries to process")
        return

    try:
        # Get the highest delivery number from existing deliveries
        max_delivery_num = delivery_num
        if existing_deliveries:
            max_delivery_id = max(int(d['delivery_id'].replace('DIVY', '')) for d in existing_deliveries)
            max_delivery_num = max(max_delivery_id, delivery_num)

        validated_deliveries = []  # Store deliveries that pass all validations

        # Pre-validate all deliveries before making any file changes
        for i, d in enumerate(new_deliveries, start=max_delivery_num + 1):
            delivery_id = f"DIVY{i:03}"
            try:
                print(f"\nValidating delivery {delivery_id}...")

                # Validate all required fields are present
                required_fields = ['driver_id', 'vehicle_id', 'vehicle_type', 'route', 'going_load', 'return_load',
                                   'total_profit']
                missing_fields = [field for field in required_fields if field not in d or not d[field]]

                if missing_fields:
                    print(f"Delivery {delivery_id} missing required fields: {', '.join(missing_fields)}")
                    continue

                # Calculate and validate total load
                try:
                    total_load = float(d["going_load"]) + float(d["return_load"])
                except (ValueError, TypeError) as e:
                    print(f"Error calculating load for delivery {delivery_id}: {e}")
                    continue

                # Collect and validate order IDs
                order_ids = []
                for order in d["going_orders"] + d["return_orders"]:
                    if not isinstance(order, dict) or 'order_id' not in order:
                        print(f"Invalid order format in delivery {delivery_id}")
                        break
                    order_ids.append(order["order_id"])

                if not order_ids:
                    print(f"No valid orders found for delivery {delivery_id}")
                    continue

                # Create validated delivery object
                validated_delivery = {
                    "delivery_id": delivery_id,
                    "date": today_date,
                    "driver_id": d["driver_id"],
                    "vehicle_id": d["vehicle_id"],
                    "vehicle_type": d["vehicle_type"],
                    "route": d["route"],
                    "total_load": total_load,
                    "total_profit": d["total_profit"],
                    "order_ids": order_ids,
                    "current_location": locations[d["route"]][0]
                }

                validated_deliveries.append(validated_delivery)
                print(f"Delivery {delivery_id} passed validation")

            except Exception as e:
                print(f"Validation failed for delivery {delivery_id}: {e}")
                continue

        if not validated_deliveries:
            print("No deliveries passed validation. No changes made to any files.")
            return

        # Now process all validated deliveries
        print(f"\nProcessing {len(validated_deliveries)} validated deliveries...")

        # Update delivery.txt
        with open("delivery.txt", "w") as file:
            file.write(f"{max_delivery_num + len(validated_deliveries)}\n")
            file.write("delivery_id, order_ids, driver_id, vehicle_id, route, "
                       "vehicle_load, profit, date\n")

            # Write existing deliveries
            for d in existing_deliveries:
                order_ids_str = f"[{' '.join(d['order_ids'])}]"
                file.write(f"{d['delivery_id']}, {order_ids_str}, {d['driver_id']}, {d['vehicle_id']}, "
                           f"{d['route']}, {d['vehicle_load']}, {d['profit']}, {d['date']}\n")

            # Write new validated deliveries
            for d in validated_deliveries:
                order_ids_str = f"[{' '.join(d['order_ids'])}]"
                file.write(f"{d['delivery_id']}, {order_ids_str}, {d['driver_id']}, {d['vehicle_id']}, "
                           f"{d['route']}, {d['total_load']:.2f}, {d['total_profit']}, {d['date']}\n")

                # Update driver management
                d_update_driver_management(
                    driver_id=d['driver_id'],
                    vehicle_id=d['vehicle_id'],
                    route=d['route'].replace('Route', ''),
                    current_location=d['current_location'],
                    trip_status="None",
                    last_update_time="None",
                    assigned_delivery=d['delivery_id']
                )

                # Update fuel management
                with open("fuel_management.txt", "a") as f_file:
                    f_file.write(f"{d['vehicle_id']}, {d['vehicle_type']}, None, None, {d['route']}, "
                                 f"{d['total_load']:.2f}, {d['total_profit']}, {today_date}\n")

                # Update order statuses
                update_order_status(d['order_ids'], d['current_location'], "Assigned to delivery")

        print(f"Successfully processed {len(validated_deliveries)} deliveries")

    except Exception as e:
        print(f"Error in process_deliveries: {e}")
        print("No changes were made to any files due to error")

def auto_sort_order(delivery_num, existing_deliveries, today_date):
    """
    Automatically sort and process orders
    """
    routes = init_routes()
    _, orders = retrieve_orders("orders_info.txt")

    if not orders:
        print("No orders to process")
        return

    # Process orders
    for order in orders:
        if process_order(routes, order):
            print(f"Order {order['order_id']} has been successfully sorted")
        else:
            print(f"Order {order['order_id']} could not be sorted")

    process_deliveries(delivery_num, existing_deliveries, routes, today_date)

def view_deliveries(today_date):
    """
    Display and manage deliveries
    """
    while True:
        delivery_num, existing_deliveries = read_delivery_file()

        if not existing_deliveries:
            print(dividing_line)
            print("Deliveries History:")
            print("No deliveries found. Please assign new delivery!")
        else:
            # Calculate maximum width needed for Order IDs column
            max_order_ids_length = max(
                len(" ".join(d["order_ids"])) + 4  # Add space for brackets and padding
                for d in existing_deliveries
            )
            order_ids_width = max(max_order_ids_length, 15)  # Minimum width of 15

            print(dividing_line)
            print("Deliveries History:")
            print(f"|{'Delivery ID':^11}|{'Order IDs':^{order_ids_width}}|{'Driver ID':^11}|"
                  f"{'Vehicle ID':^10}|{'Route':^7}|{'Vehicle Load':^14}|{'Profit':^10}|{'Date':^15}|")

            print(f"|{'-' * 11}|{'-' * order_ids_width}|{'-' * 11}|{'-' * 10}|"
                  f"{'-' * 7}|{'-' * 14}|{'-' * 10}|{'-' * 15}|")

            for d in existing_deliveries:
                order_ids_str = f"[{' '.join(d['order_ids'])}]"
                print(f"|{d['delivery_id']:^11}|{order_ids_str:^{order_ids_width}}|"
                      f"{d['driver_id']:^11}|{d['vehicle_id']:^10}|{d['route']:^7}|"
                      f"{d['vehicle_load'] + 'kg':^14}|{'RM' + d['profit']:^10}|{d['date']:^15}|")

        print()
        print("\nChoose next action:\n"
              "1) Assign New Delivery \n"
              "2) Return to Admin Dashboard.")
        choice = input(">>> Enter your choice: ").strip()

        if choice == "1":
            auto_sort_order(delivery_num, existing_deliveries, today_date)
            if input(">>> Press R to return to View Deliveries: ").strip().upper() == "R":
                continue

        elif choice == "2":
            print("Returning to Admin Dashboard...")
            break
        break


while True:
    new_user = input(">>> Are you a new user? 🚼 (y/n): ")
    if new_user.lower().strip() == "y":
        register()

    elif new_user.lower().strip() == "n":
        login()

    else:
        print("Invalid input. Please enter 'y' or 'n'.")

