import pandas as pd
import streamlit as st

from agents.charts import histogram
from agents.data_agent import dataset_summary
from agents.insight_agent import generate_insights
from agents.qa_agent import answer_question
from agents.reasoning_agent import reasoning_pipeline
from reports.report_agent import create_report

st.set_page_config(
    page_title="DataSense AI Agent",
    layout="wide"
)

st.title("📊 DataSense AI Agent")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:

        # Load CSV
        if uploaded_file.name.endswith(".csv"):

            try:
                df = pd.read_csv(uploaded_file)

            except UnicodeDecodeError:

                uploaded_file.seek(0)

                df = pd.read_csv(
                    uploaded_file,
                    encoding="latin1"
                )

        # Load Excel
        elif uploaded_file.name.endswith(".xlsx"):

            df = pd.read_excel(uploaded_file)

        else:
            st.error("Unsupported file type")
            st.stop()

        st.success("Dataset loaded successfully")

        # Preview
        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        # Shape
        st.subheader("Shape")
        st.write(df.shape)

        # Summary
        summary = dataset_summary(df)

        st.subheader("Summary")
        st.json(summary)

        # Insights
        st.subheader("Insights")

        insights = generate_insights(df)

        for item in insights:
            st.write("✅", item)

        # Numeric Columns
        numeric_cols = df.select_dtypes(
            include="number"
        ).columns.tolist()

        st.subheader("Numeric Columns")
        st.write(numeric_cols)

        # Histogram
        if len(numeric_cols) > 0:

            st.subheader(
                "Distribution Analysis"
            )

            selected_col = st.selectbox(
                "Select Column",
                numeric_cols
            )

            fig = histogram(
                df,
                selected_col
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # Missing Values
        st.subheader("Missing Values")

        missing_df = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values
        })

        st.dataframe(missing_df)



        # Ask My Data
        st.subheader("Ask My Data")

        st.info("""
               Example Questions:

               • How many rows?
               • How many columns?
               • Missing values?
               • Duplicate rows?
               • What is the dataset shape?
               """)

        question = st.text_input(
            "Ask a question"
        )

        if question:

            answer = answer_question(
                df,
                question
            )

            st.write(answer)

    except Exception as e:

        st.error(
            f"Error loading file: {str(e)}"
        )

st.subheader("PDF Report")

if st.button("Generate Report"):

    report_path = create_report(
        summary,
        insights
    )

    st.success(
        "Report Generated Successfully"
    )

    with open(
        report_path,
        "rb"
    ) as file:

        st.download_button(
            label="Download PDF Report",
            data=file,
            file_name="DataSense_Report.pdf",
            mime="application/pdf"
        )