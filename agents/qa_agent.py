def answer_question(df, question):

    question = question.lower()

    if "row" in question:
        return f"Dataset contains {len(df)} rows."

    elif "column" in question:
        return f"Dataset contains {len(df.columns)} columns."

    elif "missing" in question:
        return f"Dataset contains {df.isnull().sum().sum()} missing values."

    elif "duplicate" in question:
        return f"Dataset contains {df.duplicated().sum()} duplicate rows."

    elif "shape" in question:
        return f"Dataset shape is {df.shape}"

    else:
        return """
        Try asking:
        • How many rows?
        • How many columns?
        • Missing values?
        • Duplicate rows?
        """