import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# =============================
# LOAD DATA
# =============================
@st.cache_data
def load_data():
    return pd.read_csv("hr_analytics_payroll.csv", parse_dates=["Joining_Date", "Exit_Date"])

df = load_data()

# =============================
# SIDEBAR FILTERS
# =============================
st.sidebar.header("🔍 Filters")

dept = st.sidebar.multiselect(
    "Select Department",
    df["Department"].unique(),
    default=df["Department"].unique()
)

location = st.sidebar.multiselect(
    "Work Location",
    df["Work_Location"].unique(),
    default=df["Work_Location"].unique()
)

df = df[
    (df["Department"].isin(dept)) &
    (df["Work_Location"].isin(location))
]

# =============================
# KPI METRICS
# =============================
st.markdown("<h1 style='text-align: center; color: #1f77b4;'>📊 HR Analytics Dashboard</h1>", unsafe_allow_html=True)
st.markdown("---")

total_emp = df["Employee_ID"].nunique()
attrition_rate = round((df["Attrition"] == "Yes").mean() * 100, 2)
avg_salary = round(df["Monthly_Salary"].mean(), 0)
total_payroll = round(df["Net_Pay"].sum(), 0)

col1, col2, col3, col4 = st.columns(4)
col1.metric("👥 Total Employees", total_emp)
col2.metric("🚪 Attrition Rate (%)", attrition_rate)
col3.metric("💰 Avg Salary", f"${avg_salary:,.0f}")
col4.metric("🏦 Total Payroll", f"${total_payroll:,.0f}")

st.divider()

# =============================
# ATTRITION BY DEPARTMENT
# =============================
col1, col2 = st.columns(2)

dept_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Department")["Employee_ID"]
    .count()
    .reset_index()
)

fig1 = px.bar(
    dept_attr,
    x="Department",
    y="Employee_ID",
    title="Attrition by Department",
    text_auto=True,
    color="Employee_ID",
    color_continuous_scale=px.colors.sequential.Tealgrn,
)

col1.plotly_chart(fig1, use_container_width=True)

# =============================
# SALARY VS ATTRITION
# =============================
salary_attr = (
    df.groupby("Attrition")["Monthly_Salary"]
    .mean()
    .reset_index()
)

fig2 = px.bar(
    salary_attr,
    x="Attrition",
    y="Monthly_Salary",
    title="Average Salary vs Attrition",
    text_auto=True,
    color="Monthly_Salary",
    color_continuous_scale=px.colors.sequential.Aggrnyl,
)

col2.plotly_chart(fig2, use_container_width=True)

st.divider()

# =============================
# EXPERIENCE ATTRITION
# =============================
df["Experience_Band"] = pd.cut(
    df["Experience_Years"],
    bins=[0,2,5,10,20,35],
    labels=["0-2","3-5","6-10","11-20","20+"]
)

exp_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Experience_Band")["Employee_ID"]
    .count()
    .reset_index()
)

fig3 = px.line(
    exp_attr,
    x="Experience_Band",
    y="Employee_ID",
    markers=True,
    title="Attrition by Experience Level",
    line_shape="spline",
    color_discrete_sequence=px.colors.qualitative.Plotly
)

st.plotly_chart(fig3, use_container_width=True)

# =============================
# GENDER & PERFORMANCE ATTRITION
# =============================
col1, col2 = st.columns(2)

gender_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Gender")["Employee_ID"]
    .count()
    .reset_index()
)

fig4 = px.pie(
    gender_attr,
    names="Gender",
    values="Employee_ID",
    title="Gender-wise Attrition",
    color_discrete_sequence=px.colors.sequential.RdBu
)

col1.plotly_chart(fig4, use_container_width=True)

perf_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Performance_Rating")["Employee_ID"]
    .count()
    .reset_index()
)

fig5 = px.bar(
    perf_attr,
    x="Performance_Rating",
    y="Employee_ID",
    title="Performance Rating vs Attrition",
    text_auto=True,
    color="Employee_ID",
    color_continuous_scale=px.colors.sequential.Bluyl
)

col2.plotly_chart(fig5, use_container_width=True)

st.divider()

# =============================
# WORK LOCATION & OVERTIME
# =============================
col1, col2 = st.columns(2)

loc_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Work_Location")["Employee_ID"]
    .count()
    .reset_index()
)

fig6 = px.bar(
    loc_attr,
    x="Work_Location",
    y="Employee_ID",
    title="Attrition by Work Location",
    text_auto=True,
    color="Employee_ID",
    color_continuous_scale=px.colors.sequential.Teal
)

col1.plotly_chart(fig6, use_container_width=True)

ot_attr = (
    df[df["Attrition"] == "Yes"]
    .groupby("Overtime")["Employee_ID"]
    .count()
    .reset_index()
)

fig7 = px.bar(
    ot_attr,
    x="Overtime",
    y="Employee_ID",
    title="Overtime Impact on Attrition",
    text_auto=True,
    color="Employee_ID",
    color_continuous_scale=px.colors.sequential.Agsunset
)

col2.plotly_chart(fig7, use_container_width=True)

st.divider()

# =============================
# JOINING VS EXIT TREND
# =============================
join_trend = df.groupby(df["Joining_Date"].dt.year)["Employee_ID"].count().reset_index()
exit_trend = df.groupby(df["Exit_Date"].dt.year)["Employee_ID"].count().reset_index()

fig8 = px.line(
    join_trend,
    x="Joining_Date",
    y="Employee_ID",
    title="Employee Joining Trend",
    markers=True,
    line_shape="spline",
    color_discrete_sequence=["#636EFA"]
)

fig9 = px.line(
    exit_trend,
    x="Exit_Date",
    y="Employee_ID",
    title="Employee Exit Trend",
    markers=True,
    line_shape="spline",
    color_discrete_sequence=["#EF553B"]
)

col1, col2 = st.columns(2)
col1.plotly_chart(fig8, use_container_width=True)
col2.plotly_chart(fig9, use_container_width=True)