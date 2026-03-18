import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from sklearn.linear_model import LinearRegression
import numpy as np

plt.style.use("seaborn-v0_8")

st.set_page_config(page_title="Quản lý tài chính cá nhân", layout="wide")

st.title("💰 Hệ thống quản lý tài chính cá nhân")

# =========================
# ĐỌC DỮ LIỆU
# =========================

file_path = "du_lieu/tai_chinh.csv"

try:
    df = pd.read_csv(file_path)
    df.columns = df.columns.str.lower().str.replace(" ", "_")
except:
    df = pd.DataFrame(columns=[
        "date","description","amount",
        "transaction_type","category","account_name"
    ])

# =========================
# MENU
# =========================

menu = st.sidebar.selectbox(
    "📌 Điều hướng",
    [
        "📊 Tổng quan tài chính",
        "➕ Thêm giao dịch",
        "📑 Lịch sử giao dịch",
        "📈 Dự báo chi tiêu"
    ]
)

# =========================
# XỬ LÝ THỜI GIAN
# =========================

if len(df) > 0:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["year_month"] = df["date"].dt.to_period("M")

# =====================================================
# DASHBOARD
# =====================================================

if menu == "📊 Tổng quan tài chính":

    st.header("📊 Tổng quan tài chính")

    income = df[df["transaction_type"]=="credit"]["amount"].sum()
    expense = df[df["transaction_type"]=="debit"]["amount"].sum()
    balance = income + expense

    col1,col2,col3 = st.columns(3)

    col1.metric("💰 Tổng thu nhập",f"{income:,.0f} VND")
    col2.metric("💸 Tổng chi tiêu",f"{expense:,.0f} VND")
    col3.metric("🏦 Số dư hiện tại",f"{balance:,.0f} VND")

    st.divider()

    expense_df = df[df["transaction_type"]=="debit"]

    if len(expense_df) > 0:

        # =================
        # PIE CHART
        # =================

        st.subheader("Phân bổ chi tiêu theo nhóm")

        pie = px.pie(
            expense_df,
            names="category",
            values="amount"
        )

        st.plotly_chart(pie, use_container_width=True)

        category_sum = expense_df.groupby("category")["amount"].sum()
        monthly = expense_df.groupby("year_month")["amount"].sum()

        # =================
        # HÀNG 1
        # =================

        col1,col2 = st.columns(2)

        with col1:

            fig1, ax1 = plt.subplots(figsize=(5,3))

            category_sum.plot(
                kind="bar",
                color="#3498db",
                ax=ax1
            )

            ax1.set_title("Chi tiêu theo danh mục")

            st.pyplot(fig1)

        with col2:

            fig2, ax2 = plt.subplots(figsize=(5,3))

            monthly.plot(
                kind="line",
                marker="o",
                color="#e74c3c",
                ax=ax2
            )

            ax2.set_title("Xu hướng chi tiêu theo tháng")

            st.pyplot(fig2)

        # =================
        # HÀNG 2
        # =================

        col3,col4 = st.columns(2)

        with col3:

            fig3, ax3 = plt.subplots(figsize=(5,3))

            expense_df.groupby("account_name")["amount"].sum().plot(
                kind="bar",
                color="#2ecc71",
                ax=ax3
            )

            ax3.set_title("Chi tiêu theo tài khoản")

            st.pyplot(fig3)

        with col4:

            fig4, ax4 = plt.subplots(figsize=(5,3))

            expense_df.groupby("category")["amount"].count().plot(
                kind="bar",
                color="#f39c12",
                ax=ax4
            )

            ax4.set_title("Số lượng giao dịch theo danh mục")

            st.pyplot(fig4)

# =====================================================
# THÊM GIAO DỊCH
# =====================================================

if menu == "➕ Thêm giao dịch":

    st.header("➕ Thêm giao dịch")

    col1,col2 = st.columns(2)

    with col1:

        date = st.date_input("Ngày giao dịch")
        description = st.text_input("Mô tả giao dịch")
        amount = st.number_input("Số tiền",step=1000)

    with col2:

        transaction_type = st.selectbox(
            "Loại giao dịch",
            ["Chi tiêu","Thu nhập"]
        )

        category = st.selectbox(
            "Danh mục",
            [
                "Ăn uống",
                "Di chuyển",
                "Mua sắm",
                "Giải trí",
                "Nhà ở",
                "Hóa đơn",
                "Khác"
            ]
        )

        account = st.selectbox(
            "Tài khoản",
            [
                "Tiền mặt",
                "Ngân hàng",
                "Thẻ tín dụng"
            ]
        )

    if st.button("💾 Lưu giao dịch"):

        if transaction_type == "Chi tiêu":

            transaction_type_db = "debit"
            amount = -abs(amount)

        else:

            transaction_type_db = "credit"
            amount = abs(amount)

        new_data = {
            "date": date,
            "description": description,
            "amount": amount,
            "transaction_type": transaction_type_db,
            "category": category,
            "account_name": account
        }

        df_new = pd.DataFrame([new_data])

        df = pd.concat([df, df_new], ignore_index=True)

        df.to_csv(file_path, index=False)

        st.success("Đã lưu giao dịch")

# =====================================================
# LỊCH SỬ
# =====================================================

if menu == "📑 Lịch sử giao dịch":

    st.header("📑 Lịch sử giao dịch")

    st.dataframe(df, use_container_width=True)

# =====================================================
# DỰ BÁO
# =====================================================

if menu == "📈 Dự báo chi tiêu":

    st.header("📈 Dự báo chi tiêu")

    expense_df = df[df["transaction_type"]=="debit"]

    monthly = expense_df.groupby("year_month")["amount"].sum()

    if len(monthly) > 2:

        y = monthly.values
        X = np.arange(len(y)).reshape(-1,1)

        model = LinearRegression()
        model.fit(X,y)

        future = np.arange(len(y), len(y)+12).reshape(-1,1)

        prediction = model.predict(future)

        future_months = pd.period_range(
            start=monthly.index[-1] + 1,
            periods=12,
            freq="M"
        )

        forecast_df = pd.DataFrame({
            "Tháng": future_months.astype(str),
            "Chi tiêu dự báo": prediction
        })

        st.dataframe(forecast_df)

        fig6, ax6 = plt.subplots()

        ax6.plot(range(len(y)), y, label="Lịch sử", color="#3498db")
        ax6.plot(range(len(y), len(y)+12), prediction, label="Dự báo", color="#e74c3c")

        ax6.legend()
        ax6.set_title("Dự báo chi tiêu")

        st.pyplot(fig6)

    else:

        st.warning("⚠️ Chưa đủ dữ liệu để dự báo")