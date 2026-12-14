
import csv

class DataCleaner:

    def read_csv(self):
        print("\nOriginal CSV Data:")

        with open("input.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)

    def remove_duplicates(self):
        unique_rows = set()
        cleaned_data = []

        with open("input.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            header = next(reader)

            for row in reader:

                # Handle Missing Values
                if row[2] == "":
                    row[2] = "Unknown"

                if row[3] == "":
                    row[3] = "Unknown"

                # Remove Duplicate Records
                key = (row[1], row[2], row[3])

                if key not in unique_rows:
                    unique_rows.add(key)
                    cleaned_data.append(row)

        # Sort Data by Name
        cleaned_data.sort(key=lambda row: row[1])

        # Save Cleaned Data
        with open("cleaned_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(header)
            writer.writerows(cleaned_data)

        print("\nCleaning Completed Successfully!")
        print("Saved in cleaned_data.csv")

        print("\nCleaned Data:")
        print(header)

        for row in cleaned_data:
            print(row)


cleaner = DataCleaner()

cleaner.read_csv()
cleaner.remove_duplicates()



