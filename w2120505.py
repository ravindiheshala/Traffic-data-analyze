#Author:
#Date:
#Student ID:
import csv
# Task A: Input Validation
def validate_date_input():
    """
    Prompts the user for a date in DD MM YYYY format, validates the input for:
    - Correct data type
    - Correct range for day, month, and year
    """
    while True:
        try:
            day = int(input("Please enter the day of the survey in the format dd: "))
            if day < 1 or day > 31:
                print("Out of range - values must be in the range 1 and 31.")
                continue

            month = int(input("Please enter the month of the survey in the format MM: "))
            if month < 1 or month > 12:
                print("Out of range - values must be in the range 1 to 12.")
                continue

            year = int(input("Please enter the year of the survey in the format YYYY: "))
            if year < 2000 or year > 2024:
                print("Out of range - values must be in the range 2000 to 2024.")
                continue
            return day, month, year
        except ValueError:
            print("Integer required")

def validate_continue_input():
    """
    Prompts the user to decide whether to load another dataset:
    - Validates "Y" or "N" input
    """
    while True:
        choice = input("Do you want to load another dataset? (Y/N): ").strip().upper()
        if choice in {"Y", "N"}:
            return choice
        print("Invalid input. Please enter 'Y' for Yes or 'N' for No.")


# Task B: Processed Outcomes
def process_csv_data(file_path):
    outcomes = {
        "FileName": "",
        "Total Vehicles": 0,
        "Total Trucks": 0,
        "Electric Vehicles": 0,
        "Two-Wheeled Vehicles": 0,
        "Total Bicycles": 0,
        "Non-Turning Vehicles": 0,
        "Vehicles Over Speed Limit": 0,
        "Elm Vehicles": 0,
        "Buses Northbound": 0,
        "Scooters on Elm": 0,
        "Hanley Vehicles": 0,
        "Rain Hours": 0,
        "Truck Percentage": 0,
        "Avg Bicycles Per Hour": 0,
        "Scooter Percentage Elm": 0,
        "Peak Hour Traffic": 0,
        "Peak Hours": ""
    }

    time_traffic = {}
    peak_traffic = {}

    try:
        file_name= f"traffic_data{file_path}.csv"
        format_date= f"{file_path[:2]}/{file_path[2:4]}/{file_path[4:]}"
        with open(file_name, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Date"] != format_date:#date format
                    continue
                
                # General metrics
                if file_name:
                    outcomes["FileName"] = file_name
                outcomes["Total Vehicles"] += 1
                if row["VehicleType"] == "Truck":
                    outcomes["Total Trucks"] += 1
                if row["elctricHybrid"].strip() == "True":
                    outcomes["Electric Vehicles"] += 1
                if row["VehicleType"] in {"Bicycle", "Motorcycle", "Scooter"}:
                    outcomes["Two-Wheeled Vehicles"] += 1
                if row["VehicleType"] in {"Bicycle"}:
                    outcomes["Total Bicycles"] += 1
                if row["VehicleSpeed"].isdigit() and int(row["VehicleSpeed"]) > int(row["JunctionSpeedLimit"]):
                    outcomes["Vehicles Over Speed Limit"] += 1
                
                #calculating non turning vehicles
                non_turning_directions = ("NW", "SW", "S", "W", "SE", "NE", "N", "E")
                if row["travel_Direction_out"] == row["travel_Direction_in"] and row["travel_Direction_out"] in non_turning_directions:
                    outcomes["Non-Turning Vehicles"] += 1

                # Junction-specific metrics
                if row["JunctionName"] == "Elm Avenue/Rabbit Road":
                    outcomes["Elm Vehicles"] += 1
                    if row["travel_Direction_out"] == "N" and row["VehicleType"] == "Buss":
                        outcomes["Buses Northbound"] += 1
                    if row["VehicleType"] == "Scooter":
                        outcomes["Scooters on Elm"] += 1
                elif row["JunctionName"] == "Hanley Highway/Westway":
                    outcomes["Hanley Vehicles"] += 1

                # Hourly traffic
                hour = row["timeOfDay"].split(":")[0]
                if hour.isdigit():
                    hour = int(hour)
                    time_traffic[hour] = time_traffic.get(hour, 0) + 1
                    if row["JunctionName"] == "Hanley Highway/Westway":
                        peak_traffic[hour] = peak_traffic.get(hour, 0) + 1

                # Rain hours
                if row["Weather_Conditions"].strip().lower() == "Light Rain":
                    outcomes["Rain Hours"] += 1

            # Peak hour calculations
            if peak_traffic:
                max_traffic = max(peak_traffic.values(), default=0)
                outcomes["Peak Hour Traffic"] = max_traffic
                for hour, count in peak_traffic.items():
                    if count == max_traffic:
                        outcomes["Peak Hours"] = f"{hour:02}:00 and {hour + 1:02}:00"

            # Additional metrics
            if outcomes["Total Vehicles"]:
                outcomes["Truck Percentage"] = round(
                    (outcomes["Total Trucks"] / outcomes["Total Vehicles"]) * 100
                )
            if time_traffic:
                outcomes["Avg Bicycles Per Hour"] = round(
                    outcomes["Total Bicycles"] / len(time_traffic)
                )
            if outcomes["Elm Vehicles"]:
                outcomes["Scooter Percentage Elm"] = round(
                    (outcomes["Elm Vehicles"] / outcomes["Scooters on Elm"])
                )
        outcome_values = list(outcomes.values())
        print(outcome_values)
        return outcome_values
    except FileNotFoundError:
        print(f"Error: The file {file_path} does not exist.")
        return None
    except Exception as e:
        print(f"Error processing the file: {e}")
        return None

def display_outcomes(outcomes):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    print(f"data file selected is {outcomes[0]}")
    print(f"The total number of vehicles recorded for this date is {outcomes[1]}")
    print(f"The total number of trucks recorded for this date is {outcomes[2]}")
    print(f"The total number of electric vehicles for this date is {outcomes[3]}")
    print(f"The total number of two-wheeled vehicles for this date is {outcomes[4]}")
    print(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {outcomes[9]}")
    print(f"The total number of Vehicles through both junctions not turning left or right is {outcomes[6]}")
    print(f"The percentage of total vehicles recorded that are trucks for this date is {outcomes[-5]}%")
    print(f"the average number of Bikes per hour for this date is {outcomes[-4]}")
    print(f"The total number of Vehicles recorded as over the speed limit for this date is {outcomes[7]}")
    print(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcomes[8]}")
    print(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {outcomes[-7]}")
    print(f"{outcomes[-3]}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.")
    print(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {outcomes[-2]}")
    print(f"The most vehicles through Hanley Highway/Westway were recorded between {outcomes[-1]}")
    print(f"The number of hours of rain for this date is {outcomes[12]}")


# Task C: Save Results to Text File
def save_results_to_file(outcomes, file_name="results.txt"):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    with open(file_name, 'a+', encoding='utf-8') as file:
        file.write(f"data file selected is {outcomes[0]}\n")
        file.write(f"The total number of vehicles recorded for this date is {outcomes[1]}\n")
        file.write(f"The total number of trucks recorded for this date is {outcomes[2]}\n")
        file.write(f"The total number of electric vehicles for this date is {outcomes[3]}\n")
        file.write(f"The total number of two-wheeled vehicles for this date is {outcomes[4]}\n")
        file.write(f"The total number of Busses leaving Elm Avenue/Rabbit Road heading North is {outcomes[9]}\n")
        file.write(f"The total number of Vehicles through both junctions not turning left or right is {outcomes[6]}\n")
        file.write(f"The percentage of total vehicles recorded that are trucks for this date is {outcomes[-5]}%\n")
        file.write(f"the average number of Bikes per hour for this date is {outcomes[-4]}\n")
        file.write(f"The total number of Vehicles recorded as over the speed limit for this date is {outcomes[7]}\n")
        file.write(f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is {outcomes[8]}\n")
        file.write(f"The total number of vehicles recorded through Hanley Highway/Westway junction is {outcomes[-7]}\n")
        file.write(f"{outcomes[-3]}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.\n")
        file.write(f"The highest number of vehicles in an hour on Hanley Highway/Westway is {outcomes[-2]}\n")
        file.write(f"The most vehicles through Hanley Highway/Westway were recorded between {outcomes[-1]}\n")
        file.write(f"The number of hours of rain for this date is {outcomes[12]}\n")
        file.write(f"\n\n*************************************************************\n\n\n")

# if you have been contracted to do this assignment please do not remove this line

def main():
    while True:
        date, month, year = validate_date_input()
        output = process_csv_data(f"{str(date).zfill(2)}{str(month).zfill(2)}{str(year)}")
        display_outcomes(output)
        save_results_to_file(output)
        again = validate_continue_input()
        if again != 'Y':
            break
main()
