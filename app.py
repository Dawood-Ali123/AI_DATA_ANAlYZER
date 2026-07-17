import streamlit as st
from src.loader import load_data
from src.stats import get_stats
from src.charts import (
    gender_chart,
    age_distribution_chart,
    population_by_uc_chart,
    family_size_chart
)
st.set_page_config(
    page_title="AI Data Analyst",
    layout="wide"
)
st.title("📊 AI Area Data Analyst")
df=load_data("data/area_data.xlsx")
stats=get_stats(df)
col1,col2,col3=st.columns(3)
with col1:
    st.metric(
        "Total Population",
        stats["Total Population"]
    )
    st.metric(
        "Male Population",
        stats["Male Population"]
    )
    st.metric(
        "Female Population",
        stats["Female Population"]
    )
with col2:
    st.metric(
        "Total Houses",
        stats["Total Houses"]
    )
    st.metric(
        "Average Age",
        stats["Average Age"]
    )
    st.metric(
        "Children(<18)",
        stats["Children (<18)"]
    )
with col3:
    st.metric(
        "Senior Citizens (<60)",
        stats["Senior Citizens (>60)"]
    )
    st.metric(
        "Disabled People",
        stats["Disabled People"]
    )
    st.metric(
        "Total UCs",
        stats["Total UCs"]
    )
st.divider()
st.subheader("Charts")
st.plotly_chart(
    gender_chart(df),
    use_container_width=True
)
st.plotly_chart(
    age_distribution_chart(df),
    use_container_width=True
)
st.plotly_chart(
    family_size_chart(df),
    use_container_width=True
)