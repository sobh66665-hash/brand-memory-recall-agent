from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Brand Memory Recall Agent", page_icon="🧠", layout="wide")
st.title("🧠 Brand Memory Recall Agent")
st.caption("نموذج أولي مستقل — لا يتصل بـ Lovable ولا ينشر أو يرسل أي شيء.")

DATA_FILE = Path("data/portfolio_seed.csv")
REQUIRED_COLUMNS = ["project_name", "brand_or_project", "purpose", "status", "validation_status"]

@st.cache_data
def load_projects():
    if not DATA_FILE.exists():
        return pd.DataFrame(columns=REQUIRED_COLUMNS)
    df = pd.read_csv(DATA_FILE).fillna("")
    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            df[col] = ""
    return df

projects = load_projects()
c1, c2, c3 = st.columns(3)
c1.metric("المشروعات المسجلة", len(projects))
c2.metric("تحتاج تحققًا", int((projects["validation_status"].astype(str).str.lower() != "validated").sum()) if len(projects) else 0)
c3.metric("تكاملات خارجية", "0")

st.subheader("محفظة المشروعات")
if projects.empty:
    st.info("لا توجد بيانات بعد. أضف بيانات المشروعات إلى data/portfolio_seed.csv.")
else:
    search = st.text_input("ابحث عن مشروع أو براند")
    view = projects.copy()
    if search:
        mask = view.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        view = view[mask]
    st.dataframe(view, use_container_width=True, hide_index=True)

st.subheader("مخطط استدعاء البراند")
st.write("هذه المرحلة لا تفترض نتائج نفسية أو تأثيرًا على اللاوعي. سنسجل محفزات الاستدعاء كفرضيات قابلة للاختبار.")
with st.form("cue_form"):
    brand = st.text_input("اسم البراند")
    situation = st.selectbox("الموقف اليومي", ["بداية يوم العمل", "استراحة بعد يوم مرهق", "التخطيط للأسبوع", "وقت شراء أو مقارنة", "موقف آخر"])
    cue = st.text_area("محفز الاستدعاء المقترح", placeholder="مثال: عادة يومية أو حاجة واضحة تربط الموقف بالبراند")
    rationale = st.text_area("لماذا قد يعمل؟ (فرضية، لا حقيقة مثبتة)")
    submitted = st.form_submit_button("معاينة الفرضية")
if submitted:
    if not brand.strip() or not cue.strip():
        st.warning("أدخل اسم البراند ومحفز الاستدعاء.")
    else:
        st.markdown("**FACT:** لم يتم اختبار هذه الفرضية بعد.")
        st.markdown(f"**ASSUMPTION:** في موقف «{situation}»، قد يساعد المحفز التالي على تذكر «{brand}»: {cue}")
        st.markdown(f"**RECOMMENDATION:** اختبرها بمقابلات أو اختبار تذكر بسيط قبل اعتمادها. {rationale}")
        st.markdown("**DECISION:** لم يُتخذ قرار اعتماد أو نشر.")

st.subheader("ضوابط التشغيل")
st.markdown("- قراءة البيانات المحلية فقط.\n- لا اتصال بـ Lovable أو خدمات خارجية.\n- لا نشر أو رسائل أو إنفاق.\n- كل بيانات البذرة غير مؤكدة حتى التحقق منها.")
