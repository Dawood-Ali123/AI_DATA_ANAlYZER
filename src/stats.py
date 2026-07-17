import pandas as pd
def get_stats(df):
    total_population=len(df)
    male_population=len(
        df[df["Gender"]=="مرد"]
    )
    female_population=len(
        df[df["Gender"]== "عورت"]
    )
    total_houses=df["HouseCode"].nunique()
    average_age=round(df["MemberAge"].mean(),2)
    total_uc=df["UC"].nunique()
    maximum_age=df["MemberAge"].max()
    minimum_age=df['MemberAge'].min()
    stats={
        "Total Population":total_population,
        "Male Population":male_population,
        "Female Population":female_population,
        "Total Houses":total_houses,
        "Average Age":average_age,
        "Maximum Age":maximum_age,
        "Minimum Age":minimum_age,
        "Children (<18)":len(df[df["MemberAge"]<18]),
        "Adults(18-60)":len(df[(df["MemberAge"]>=18)&(df["MemberAge"]<=60)]),
        "Senior Citizens (>60)":len(df["MemberAge"]>60),
        "Disabled People":len(df[df['IsDisabled']==True]),
        "Total UCs":total_uc,
        "Total Caders":df["NameofCadre"].nunique()
    }
    return stats