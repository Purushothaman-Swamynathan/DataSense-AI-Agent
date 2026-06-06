def generate_insights(df):

    insights = []

    insights.append(
        f"Dataset contains {len(df)} rows"
    )

    insights.append(
        f"Dataset contains {len(df.columns)} columns"
    )

    return insights