import streamlit as st

st.set_page_config(
    page_title="Thẩm định khoản vay",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 APP CHO VAY ONLINE KHÁCH HÀNG CÁ NHÂN_ĐỀ TÀI 6_Phạm Quang Bảo")

st.write("Nhập thông tin khách hàng để tính DTI, LTV và đưa ra kết luận cho vay.")

# Nhập thông tin khoản vay
st.header("1. Thông tin khoản vay")

STV = st.number_input(
    "Nhập số tiền muốn vay (triệu đồng)",
    min_value=0.0,
    step=10.0
)

TGV = st.number_input(
    "Nhập thời gian vay (số năm)",
    min_value=0.0,
    step=1.0
)

LSV = st.number_input(
    "Nhập lãi suất cho vay (dạng thập phân, ví dụ 0.12 = 12%)",
    min_value=0.0,
    step=0.01,
    format="%.4f"
)

# Nhập thông tin thu nhập
st.header("2. Thông tin tài chính khách hàng")

TN = st.number_input(
    "Nhập thu nhập hàng tháng (triệu đồng/tháng)",
    min_value=0.0,
    step=1.0
)

SNTGD = st.number_input(
    "Nhập số người trong gia đình",
    min_value=0,
    step=1
)

CPSH = 5

PTMC = st.number_input(
    "Nhập số tiền phải trả cho khoản vay cũ mỗi tháng (triệu đồng)",
    min_value=0.0,
    step=1.0
)

# Nhập thông tin tài sản bảo đảm
st.header("3. Thông tin tài sản bảo đảm")

GTTSDB = st.number_input(
    "Nhập giá trị tài sản đảm bảo (triệu đồng)",
    min_value=0.0,
    step=10.0
)

STKH = st.number_input(
    "Nhập số tuổi của khách hàng",
    min_value=0,
    step=1
)

# Nút tính toán
if st.button("Thẩm định khoản vay"):
    if TGV == 0:
        st.error("Thời gian vay phải lớn hơn 0.")
    elif GTTSDB == 0:
        st.error("Giá trị tài sản đảm bảo phải lớn hơn 0.")
    elif TN - SNTGD * CPSH <= 0:
        st.error("Thu nhập còn lại sau chi phí sinh hoạt phải lớn hơn 0.")
    else:
        PTMM = (STV / (TGV * 12)) + (STV * (LSV / 12))
        DTI = (PTMC + PTMM) / (TN - SNTGD * CPSH)
        LTV = STV / GTTSDB

        st.subheader("Kết quả thẩm định")

        st.write(f"Số tiền phải trả khoản vay mới mỗi tháng: **{PTMM:.2f} triệu đồng**")
        st.write(f"Chỉ số DTI là: **{DTI * 100:.2f}%**")
        st.write(f"Chỉ số LTV là: **{LTV * 100:.2f}%**")

        if DTI <= 0.7 and LTV <= 0.7 and 18 <= STKH <= 70:
            st.success("Kết luận: ĐƯỢC CHO VAY")
        else:
            st.error("Kết luận: KHÔNG ĐƯỢC VAY")

            st.write("Lý do có thể không đạt:")

            if DTI > 0.7:
                st.write("- DTI lớn hơn 70%, khách hàng có áp lực trả nợ cao.")
            if LTV > 0.7:
                st.write("- LTV lớn hơn 70%, tỷ lệ vay trên tài sản đảm bảo quá cao.")
            if STKH < 18 or STKH > 70:
                st.write("- Tuổi khách hàng không nằm trong khoảng từ 18 đến 70.")
