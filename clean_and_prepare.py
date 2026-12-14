import pandas as pd


def main():
    input_path = "BankChurners.csv"
    output_path = "BankChurners_Cleaned-v2.csv"

    df = pd.read_csv(input_path)

    # Drop model-derived Naive Bayes columns
    nb_cols = [c for c in df.columns if "Naive_Bayes" in c]
    df = df.drop(columns=nb_cols)

    # Trim leading/trailing whitespace on string columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Create credit utilization tiers
    df["Utilization_Tier"] = pd.cut(
        df["Avg_Utilization_Ratio"],
        bins=[-0.01, 0.05, 0.25, 0.50, 0.75, 1.01],
        labels=[
            "0-5% (Inactive)",
            "5-25% (Low)",
            "25-50% (Healthy)",
            "50-75% (High)",
            "75-100% (Maxed)",
        ],
    )

    # Create age groups
    df["Age_Group"] = pd.cut(
        df["Customer_Age"],
        bins=[25, 35, 45, 55, 65, 75],
        labels=["26-35", "36-45", "46-55", "56-65", "66-75"],
    )

    df.to_csv(output_path, index=False)
    print(f"Exported {output_path} with shape {df.shape}")


if __name__ == "__main__":
    main()
