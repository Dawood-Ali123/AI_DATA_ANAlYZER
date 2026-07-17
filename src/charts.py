import plotly.express as px
def gender_chart(df):
    gender_count=df["Gender"].value_counts()
    fig=px.pie(
        values=gender_count.values,
        names=gender_count.index,
        title="Gender Distribution"
    )
    return fig
def age_distribution_chart(df):
    fig=px.histogram(
        df,
        x="MemberAge",
        nbins=20,
        title="Age Distrribution"
    )
    return fig
def population_by_uc_chart(df):
    uc_population=(
        df.groupby("UC")
        .size()
        .reset_index(name="Population")
    )
    fig=px.bar(
        uc_population,
        x="UC",
        y="Population",
        title="Population by UC"
    )
    return fig
def family_size_chart(df):
    family_size=(
        df.groupby("HouseCode")
        .size()
        .reset_index(name="Family Size")
    )
    fig=px.histogram(
        family_size,
        x="Family Size",
        nbins=15,
        title="Family size Distribution"
    )
    return fig

