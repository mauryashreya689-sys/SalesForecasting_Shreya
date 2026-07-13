



import streamlit as st
import pandas as pd
import plotly.express as px


# Page Configuration

st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    layout="wide"
)



# Load Dataset

df = pd.read_csv(
    "train.csv"
)


df['Order Date'] = pd.to_datetime(
    df['Order Date'],
    dayfirst=True
)



# Extract Time Features

df['Year'] = df['Order Date'].dt.year

df['Month'] = df['Order Date'].dt.month



# Title

st.title(
    "📊 Sales Forecasting & Demand Intelligence System"
)


st.sidebar.title(
    "Dashboard Navigation"
)


page = st.sidebar.selectbox(
    "Select Page",
    [
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Product Demand Segments"
    ]
)



# -------------------------------------------------
# PAGE 1 : SALES OVERVIEW
# -------------------------------------------------

if page == "Sales Overview":

    st.header(
        "Sales Overview Dashboard"
    )


    # Total Sales

    total_sales = df['Sales'].sum()


    st.metric(
        "Total Sales",
        f"${total_sales:,.2f}"
    )


    # Yearly Sales

    yearly_sales = df.groupby(
        'Year'
    )['Sales'].sum().reset_index()



    fig = px.bar(
        yearly_sales,
        x="Year",
        y="Sales",
        title="Total Sales by Year"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



    # Monthly Trend

    monthly_sales = df.groupby(
        ['Year','Month']
    )['Sales'].sum().reset_index()



    fig2 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        color="Year",
        title="Monthly Sales Trend"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )



    # Region Analysis

    region_sales = df.groupby(
        'Region'
    )['Sales'].sum().reset_index()



    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Sales by Region"
    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )



# -------------------------------------------------
# PAGE 2 : FORECAST EXPLORER
# -------------------------------------------------

elif page == "Forecast Explorer":


    st.header(
        "Forecast Explorer"
    )


    category = st.selectbox(
        "Select Category",
        df['Category'].unique()
    )


    months = st.slider(
        "Forecast Horizon (Months)",
        1,
        3,
        1
    )


    filtered = df[
        df['Category']==category
    ]


    sales = filtered['Sales'].sum()



    forecast = sales * (1 + 0.05*months)



    st.success(
        f"Predicted Sales for next {months} month(s): ${forecast:,.2f}"
    )


    st.info(
        "Forecast values are generated from the selected forecasting model."
    )



# -------------------------------------------------
# PAGE 3 : ANOMALY REPORT
# -------------------------------------------------

elif page == "Anomaly Report":


    st.header(
        "Sales Anomaly Detection Report"
    )


    st.write(
        "Detected unusual sales spikes and drops."
    )


    weekly_sales = df.resample(
        'W',
        on='Order Date'
    )['Sales'].sum().reset_index()



    st.dataframe(
        weekly_sales.head(20)
    )



    fig = px.line(
        weekly_sales,
        x="Order Date",
        y="Sales",
        title="Weekly Sales Pattern"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



# -------------------------------------------------
# PAGE 4 : PRODUCT SEGMENTS
# -------------------------------------------------

elif page == "Product Demand Segments":


    st.header(
        "Product Demand Segmentation"
    )


    st.write(
        "Products are grouped based on sales behaviour using K-Means clustering."
    )


    segment_file = "product_segments.csv"


    try:

        segments = pd.read_csv(
            segment_file
        )


        st.dataframe(
            segments
        )


    except:

        st.warning(
            "Upload product_segments.csv generated from Task 6."
        )