def answer_question(df, question):

    question = question.lower()

    if "rows" in question:
        return f"Dataset has {len(df)} rows"

    if "columns" in question:
        return f"Dataset has {len(df.columns)} columns"

    return "Question not understood"