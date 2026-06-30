import os
import pandas as pd

def process_rewards_data():
    # Keep your exact file paths
    base_folder = os.path.join(os.path.expanduser("~"), "Desktop", "Assignment", "SixthAssignment")
    input_file = os.path.join(base_folder, "RewardsData.csv")
    output_file = os.path.join(base_folder, "cleaned_data.csv")

    if not os.path.exists(input_file):
        print(f"❌ Error: Could not find 'RewardsData.csv' at: {input_file}")
        return

    print("📖 Reading RewardsData.csv...")
    df = pd.read_csv(input_file)

    # -------------------------------------------------------------
    # Task 1: Impute Row 1372 with the column average
    # -------------------------------------------------------------
    print("🧮 Calculating Zip column average...")
    
    # FIX: Convert Zip column to numeric values, turning any invalid text into NaN safely
    numeric_zips = pd.to_numeric(df['Zip'], errors='coerce')
    zip_mean = numeric_zips.mean()

    # Row 1372 maps to pandas index 1370
    target_index = 1370 

    if target_index in df.index:
        # Wrap the rounded integer in str() so it matches the string dtype
        df.at[target_index, 'Zip'] = str(round(zip_mean))
        print(f"✅ Filled Row 1372 (Index {target_index}) 'Zip' value with average: {round(zip_mean)}")
    else:
        print(f"⚠️ Warning: Index {target_index} out of bounds for this file.")

    # -------------------------------------------------------------
    # Task 2: Remove remaining empty rows and save cleaned file
    # -------------------------------------------------------------
    print("🧹 Removing rows with remaining empty cells in the 'Zip' column...")
    df = df.dropna(subset=['Zip'])
    
    # Remove rows that are empty strings or spaces
    df = df[df['Zip'].astype(str).str.strip() != '']

    print(f"💾 Saving cleaned data to: {output_file}")
    df.to_csv(output_file, index=False)
    print("🎉 Process complete! 'cleaned_data.csv' has been generated successfully.")

if __name__ == "__main__":
    process_rewards_data()