import pandas as pd

def create_sample_data():
    # Create a sample DataFrame
    df = pd.read_csv(r"D:\NCI and visa\Academics\data analytics\project\commercial_property_valuation_predictor\data\raw_data.csv")
    df = df.sample(n=100, random_state=42)  # Sample 100 rows for demonstration
    
    # Save the DataFrame to a CSV file
 
    df.to_csv(r"D:\NCI and visa\Academics\data analytics\project\commercial_property_valuation_predictor\data\sample_data.csv", index=False)
    print("Sample data created and saved")



create_sample_data()
