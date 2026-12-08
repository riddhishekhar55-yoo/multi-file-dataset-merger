import pandas as pd
import os

# STEP 1: SELECT THE DATA FOLDER

folder = "Data"

files = os.listdir(folder)

dataframes = []

# STEP 2: READ ALL CSV FILES

for file in files:

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        # STEP 3: STANDARDIZE COLUMN NAMES

        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(r"\s+", "_", regex=True)
        )

        # STEP 4: STANDARDIZE NUMERIC DATA TYPES

        for column in df.columns:

            converted_column = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            if converted_column.notna().sum() == df[column].notna().sum():

                df[column] = converted_column

        dataframes.append((file, df))

        print("\nFile:", file)
        print("Rows:", len(df))
        print("Columns:", list(df.columns))

        print("\nData Preview:")
        print(df.head())

        print("\nData Types:")
        print(df.dtypes)


# STEP 5: CHECK COLUMN COMPATIBILITY

if len(dataframes) == 0:

    print("No CSV files found in the Data folder.")

else:

    reference_columns = set(dataframes[0][1].columns)

    for filename, df in dataframes[1:]:

        current_columns = set(df.columns)

        missing_columns = reference_columns - current_columns

        extra_columns = current_columns - reference_columns

        print("\nChecking:", filename)

        print("Missing columns:", missing_columns)
        print("Extra columns:", extra_columns)

        if not missing_columns and not extra_columns:

            print("All columns match")

        else:

            print("Columns do not match")


    # STEP 6: MERGE ALL DATAFRAMES

    merged_df = pd.concat(
        [df for filename, df in dataframes],
        ignore_index=True
    )

    print("\nMerged Dataset:")
    print(merged_df)

    print("\nTotal Rows:", len(merged_df))
    print("Total Columns:", len(merged_df.columns))


    # STEP 7: CHECK MISSING VALUES

    missing_values = merged_df.isnull().sum()

    total_missing = missing_values.sum()

    print("\nMissing Values Per Column:")
    print(missing_values)

    print("\nTotal Missing Values:", total_missing)


    # STEP 8: CHECK DUPLICATE RECORDS

    duplicate_count = merged_df.duplicated().sum()

    print("\nTotal Duplicate Rows:", duplicate_count)


    # STEP 9: CREATE OUTPUT FOLDER

    output_folder = "Output"

    os.makedirs(output_folder, exist_ok=True)


    # STEP 10: EXPORT MERGED CSV

    csv_path = os.path.join(
        output_folder,
        "merged_dataset.csv"
    )

    merged_df.to_csv(csv_path, index=False)

    print("\nMerged CSV exported successfully!")


    # STEP 11: GENERATE CLEANING REPORT

    report_path = os.path.join(
        output_folder,
        "cleaning_report.txt"
    )

    with open(report_path, "w", encoding="utf-8") as report:

        report.write("DATASET MERGING AND CLEANING REPORT\n")

        report.write("=" * 40 + "\n\n")

        report.write("SOURCE FILES\n")

        for filename, df in dataframes:

            report.write(
                f"{filename} - {len(df)} rows\n"
            )

        report.write("\nDATASET SUMMARY\n")

        report.write(f"Total files: {len(dataframes)}\n")
        report.write(f"Total rows: {len(merged_df)}\n")
        report.write(f"Total columns: {len(merged_df.columns)}\n")

        report.write("\nMISSING VALUES\n")

        report.write(missing_values.to_string())

        report.write(f"\n\nTotal missing values: {total_missing}\n")

        report.write("\nDUPLICATE RECORDS\n")

        report.write(f"Total duplicate rows: {duplicate_count}\n")

        report.write("\nOUTPUT FILE\n")

        report.write("merged_dataset.csv\n")

        report.write("\nNOTE: Missing values and duplicate records")
        report.write("\nwere detected but have not been removed or filled.")

    print("Cleaning report generated successfully!")

    print("\nOutput files saved inside:", output_folder)