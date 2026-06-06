import plotly.express as px

def histogram(df, column):

    fig = px.histogram(
        df,
        x=column,
        title=f"{column} Distribution"
    )

    return fig


def scatter(df, x_col, y_col):

    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        title=f"{x_col} vs {y_col}"
    )

    return fig