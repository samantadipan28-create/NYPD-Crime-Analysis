import pandas as pd
import sqlite3 as sql

conn = sql.connect("nypd.db")

df = pd.read_csv("C:\DATA ANALYTICS\PROJECT 2 - NYPD Crime Statistics\data\cleaned\processed_nypd_cleaned.csv")

df['ARREST_BORO'] = df['ARREST_BORO'].replace({
    'K': 'Brooklyn',
    'M': 'Manhattan',
    'B': 'Bronx',
    'Q': 'Queens',
    'S': 'Staten Island'
})

df['ARREST_DATE'] = pd.to_datetime(df['ARREST_DATE'], format='mixed', dayfirst=False, errors='coerce',)
df['MONTH'] = df['ARREST_DATE'].dt.month
df['YEAR'] = df['ARREST_DATE'].dt.year

df = df[df["LAW_CAT_CD"].isin(["F", "M", "V"])]

df['PERP_SEX'] = df['PERP_SEX'].replace({'M': 'Male', 'F': 'Female'})

df['LAW_CAT_CD'] = df['LAW_CAT_CD'].replace({'F': 'Felony', 'M': 'Misdemeanor', 'V': 'Violation'})

df.to_sql("arrests", conn,  if_exists="replace", index=False)


q1 = pd.read_sql("SELECT ARREST_BORO, COUNT(*) FROM arrests GROUP BY ARREST_BORO ORDER BY COUNT(*) DESC",conn)
print(q1)

q2 = pd.read_sql("SELECT OFNS_DESC, COUNT(*) FROM arrests GROUP BY OFNS_DESC ORDER BY COUNT(*) DESC LIMIT 10", conn)
print(q2)

q3 = pd.read_sql("SELECT PERP_SEX, COUNT(*) FROM arrests GROUP BY PERP_SEX ORDER BY COUNT(*) DESC", conn)
print(q3)

q4 = pd.read_sql("SELECT PERP_RACE, COUNT(*) FROM arrests GROUP BY PERP_RACE ORDER BY COUNT(*) DESC", conn)
print(q4)

q5 = pd.read_sql("SELECT AGE_GROUP, COUNT(*) FROM arrests GROUP BY AGE_GROUP ORDER BY COUNT(*) DESC", conn)
print(q5)

q6 = pd.read_sql("SELECT AGE_GROUP,OFNS_DESC, COUNT(*) FROM arrests GROUP BY AGE_GROUP, OFNS_DESC ORDER BY AGE_GROUP, COUNT(*) DESC LIMIT 10", conn)
print(q6)

q7 = pd.read_sql("SELECT MONTH, COUNT(*) FROM arrests GROUP BY MONTH ORDER BY MONTH ASC", conn)
print(q7)

q8 = pd.read_sql("SELECT LAW_CAT_CD, COUNT(*) FROM arrests GROUP BY LAW_CAT_CD ORDER BY COUNT(*) DESC ", conn)
print(q8)

q9 = pd.read_sql("SELECT ARREST_BORO, COUNT(*) FROM arrests WHERE LAW_CAT_CD = 'Felony' GROUP BY ARREST_BORO ORDER BY COUNT(*) DESC ", conn)
print(q9)

q1.columns = ["Borough", "Arrest_Count"]
q2.columns = ["Crime_Type", "Arrest_Count"]
q3.columns = ["Gender", "Arrest_Count"]
q4.columns = ["Race", "Arrest_Count"]
q5.columns = ["Age_Group", "Arrest_Count"]
q6.columns = ["Age_Group", "Crime_Type", "Arrest_Count"]
q7.columns = ["Month", "Arrest_Count"]
q8.columns = ["Law_Category", "Arrest_Count"]
q9.columns = ["Borough", "Felony_Count"]

with pd.ExcelWriter("nypd_summary.xlsx") as writer:
    
    q1.to_excel(writer, sheet_name="Q1_Borough_Arrests", index=False)
    q2.to_excel(writer, sheet_name="Q2_CRIMETYPE", index=False)
    q3.to_excel(writer, sheet_name="Q3_Gender", index=False)
    q4.to_excel(writer, sheet_name="Q4_Race", index=False)
    q5.to_excel(writer, sheet_name="Q5_AgeGroup", index=False)
    q6.to_excel(writer, sheet_name="Q6_CrimeByAge", index=False)
    q7.to_excel(writer, sheet_name="Q7_Month", index=False)
    q8.to_excel(writer, sheet_name="Q8_LawCategory", index=False)
    q9.to_excel(writer, sheet_name="Q9_Felonies", index=False)


