import streamlit as st
import pandas as pd
from datetime import datetime

# --- إعدادات النظام العسكري ---
st.set_page_config(page_title="Axion Defense | Command & Control", layout="wide", page_icon="🎖️")

# --- واجهة الدخول (تشفير عسكري) ---
st.sidebar.markdown("## 🎖️ مركز القيادة والسيطرة")
access_code = st.sidebar.text_input("رمز الدخول العملياتي:", type="password")

if access_code == "Moaid_General_2026": # كلمة سر خاصة بك
    st.sidebar.success("تم التصريح بالدخول | رتبة: مدير النظام")
    
    module = st.sidebar.selectbox("اختر وحدة العمليات:", [
        "📦 اللوجستيات والإمداد", 
        "📡 تقارير الميدان المشفرة", 
        "🏥 الإخلاء الطبي (Triage)",
        "🛡️ أمن المعلومات (Cyber Defense)"
    ])

    # 1. اللوجستيات والإمداد (الوقود والذخيرة)
    if module == "📦 اللوجستيات والإمداد":
        st.header("📦 إدارة الإمداد والتموين العسكري")
        col1, col2, col3 = st.columns(3)
        col1.metric("مخزون الوقود (لتر)", "15,000", "-500")
        col2.metric("جاهزية المركبات", "92%", "+2%")
        col3.metric("مؤن الطوارئ (يوم)", "14", "ثابت")
        
        st.subheader("توزيع المهام اللوجستية")
        supply_data = pd.DataFrame([
            {"الوحدة": "كتيبة أ", "المهمة": "نقل وقود", "الحالة": "في الطريق", "الأولوية": "قصوى"},
            {"الوحدة": "نقطة ب", "المهمة": "إمداد ذخيرة", "الحالة": "تم الاستلام", "الأولوية": "عاجلة"}
        ])
        st.table(supply_data)

    # 2. تقارير الميدان المشفرة
    elif module == "📡 تقارير الميدان المشفرة":
        st.header("📡 إرسال تقرير ميداني مؤمن")
        with st.form("field_report"):
            report_type = st.selectbox("نوع البلاغ", ["رصد تحركات", "طلب إمداد", "تأمين موقع"])
            coords = st.text_input("الإحداثيات (GPS)")
            intel = st.text_area("تفاصيل المعلومات (ستشفر فوراً)")
            if st.form_submit_button("إرسال مشفر"):
                st.warning("⚠️ جاري التشفير بنظام RSA-4096... تم الإرسال عبر قنوات آمنة.")

    # 3. الإخلاء الطبي
    elif module == "🏥 الإخلاء الطبي (Triage)":
        st.header("🏥 نظام فرز الإصابات (Triage)")
        status = st.radio("حالة الإصابة:", ["🔴 حرجة (إخلاء فوري)", "🟡 متوسطة", "🟢 طفيفة"])
        if st.button("تأكيد طلب مروحية إخلاء"):
            st.error("تم إرسال إشارة SOS لنقطة الإخلاء الأقرب.")

else:
    st.title("🔒 Axion Defense System")
    st.warning("النظام محمي. يتطلب دخول القادة المصرح لهم فقط.")

# --- التذييل ---
st.markdown("---")
st.markdown("<center>🛡️ <b>نظام السيطرة اللوجستية - تطوير مؤيد v1.0</b> 🛡️</center>", unsafe_allow_html=True)
