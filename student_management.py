
import numpy as np
import pandas as pd

PASS_MARK = 35

# Creating student dataset
students = [
    [101, "Rahul", 20, 85, "CS"],
    [102, "Priya", 21, 92, "IT"],
    [103, "Aman", 19, 76, "CS"],
    [104, "Neha", 20, 88, "IT"],
    [105, "Rohan", 22, 65, "CS"],
    [106, "Simran", 21, 95, "IT"],
    [107, "Karan", 20, 72, "CS"],
    [108, "Anjali", 19, 90, "IT"],
    [109, "Vikas", 22, 55, "CS"],
    [110, "Pooja", 20, 82, "IT"],
    [111, "Ravi", 21, 70, "Mechanical"]
]

columns = ["ID", "Name", "Age", "Marks", "Department"]

table = pd.DataFrame(students, columns=columns)


# 1. Display all student information
def display_students():
    print("\n----- STUDENT RECORDS -----")
    print(table.to_string(index=False))


# 2. Calculate marks using NumPy
def calculate_statistics():
    scores = np.asarray(table["Marks"])

    print("\n----- MARKS ANALYSIS -----")
    print("All Marks:", scores)
    print("Sum of Marks:", scores.sum())
    print("Mean Marks:", round(scores.mean(), 2))
    print("Highest Marks:", scores.max())
    print("Lowest Marks:", scores.min())
    print("Standard Deviation:", round(scores.std(), 2))
    print("Students Above 80:", np.sum(scores > 80))


# 3. Demonstrate Pandas Series and DataFrame
def pandas_operations():
    print("\n----- MARKS SERIES -----")
    series = pd.Series(table["Marks"])
    print(series)

    print("\n----- COMPLETE DATAFRAME -----")
    print(table.to_string(index=False))


# 4. Find students scoring more than 80
def find_students():
    selected = table[table["Marks"] > 80]

    print("\n----- STUDENTS ABOVE 80 MARKS -----")
    print(selected.to_string(index=False))


# 5. Arrange students according to marks
def sort_students():
    arranged = table.sort_values(
        by="Marks",
        ascending=False
    )

    print("\n----- RANKING OF STUDENTS -----")
    print(arranged.to_string(index=False))


# 6. Department-wise performance
def department_analysis():
    summary = table.groupby("Department").agg(
        Students=("ID", "size"),
        Average=("Marks", "mean"),
        Maximum=("Marks", "max"),
        Minimum=("Marks", "min")
    )

    print("\n----- DEPARTMENT PERFORMANCE -----")
    print(summary.round(2))


# 7. Count department and age frequency
def frequency_analysis():
    print("\n----- DEPARTMENT FREQUENCY -----")
    print(table["Department"].value_counts())

    print("\n----- AGE FREQUENCY -----")
    print(table["Age"].value_counts().sort_index())


# 8. Remove duplicate and incorrect records
def data_cleaning():
    additional = pd.DataFrame([
        [101, "Rahul", 20, 85, "CS"],
        [112, "Meena", 20, np.nan, None],
        [113, "Sameer", 21, 150, "ECE"]
    ], columns=columns)

    records = pd.concat(
        [table, additional],
        ignore_index=True
    )

    print("\n----- DATA BEFORE CLEANING -----")
    print(records.isna().sum())

    initial = len(records)

    records = records.drop_duplicates(
        subset=["ID"]
    ).copy()

    invalid = ~records["Marks"].between(0, 100)
    records.loc[invalid, "Marks"] = np.nan

    missing_marks = records["Marks"].isna().sum()

    average = records["Marks"].mean()

    records["Marks"] = records["Marks"].fillna(average)
    records["Department"] = records["Department"].fillna("Unknown")

    print("\n----- CLEANING SUMMARY -----")
    print("Duplicates Removed:", initial - len(records))
    print("Missing Marks Filled:", missing_marks)
    print("Remaining Records:", len(records))

    print("\n----- FINAL CLEANED DATA -----")
    print(records.to_string(index=False))


# 9. Generate complete performance report
def generate_report():
    total = len(table)
    average = table["Marks"].mean()

    print("\n========== PERFORMANCE REPORT ==========")
    print("Total Students:", total)
    print("Class Average:", round(average, 2))
    print("Maximum Score:", table["Marks"].max())
    print("Minimum Score:", table["Marks"].min())

    print("\nDepartment Average:")
    print(table.groupby("Department")["Marks"].mean().round(2))

    print("\nTop Three Performers:")
    toppers = table.nlargest(3, "Marks")

    print(toppers[["Name", "Marks", "Department"]].to_string(index=False))

    passed = (table["Marks"] >= PASS_MARK).sum()
    failed = total - passed

    print("\nPassed Students:", passed)
    print("Failed Students:", failed)


# Main menu
def run_system():

    operations = {
        1: display_students,
        2: calculate_statistics,
        3: pandas_operations,
        4: find_students,
        5: sort_students,
        6: department_analysis,
        7: frequency_analysis,
        8: data_cleaning,
        9: generate_report
    }

    while True:
        print("\n====================================")
        print("       STUDENT DATA MANAGEMENT")
        print("====================================")
        print("1. Display Student Records")
        print("2. Calculate Marks Statistics")
        print("3. Pandas Series and DataFrame")
        print("4. Find High Scoring Students")
        print("5. Sort Students by Marks")
        print("6. Department Performance")
        print("7. Frequency Analysis")
        print("8. Clean Dataset")
        print("9. Generate Final Report")
        print("10. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 10:
                print("\nThank you! System Terminated.")
                break

            operation = operations.get(choice)

            if operation is not None:
                operation()
            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Error: Please enter a numeric choice.")


if __name__ == "__main__":
    run_system()
