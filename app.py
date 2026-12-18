import streamlit as st
from datetime import datetime, time, timedelta

st.set_page_config(page_title="عملتها ولا لسه؟", page_icon="✅", layout="centered")
st.markdown("<style>body{direction:rtl;text-align:right}</style>", unsafe_allow_html=True)
st.title("عملتها ولا لسه؟ ✅")

if "tasks" not in st.session_state:
    st.session_state.tasks = []
if "done" not in st.session_state:
    st.session_state.done = []

with st.form("add"):
    name = st.text_input("المهمة")
    at = st.time_input("الوقت", value=time(9, 0))
    if st.form_submit_button("ضيف المهمة") and name.strip():
        st.session_state.tasks.append({"name": name.strip(), "time": at, "snooze": None})
        st.rerun()

now = datetime.now().time()
st.subheader("مهام النهاردة")
for i, t in enumerate(list(st.session_state.tasks)):
    due = t["snooze"] or t["time"]
    st.write(f"**{t['name']}** — {due.strftime('%H:%M')}")
    if now >= due:
        st.warning(f"عملت «{t['name']}» ولا لسه؟")
        c1, c2, c3 = st.columns(3)
        if c1.button("عملتها ✅", key=f"done{i}"):
            st.session_state.done.append(t["name"]); st.session_state.tasks.pop(i); st.rerun()
        if c2.button("لسه", key=f"later{i}"):
            t["snooze"] = (datetime.combine(datetime.today(), due) + timedelta(minutes=15)).time(); st.rerun()
        if c3.button("أجلها ساعة", key=f"snooze{i}"):
            t["snooze"] = (datetime.combine(datetime.today(), due) + timedelta(hours=1)).time(); st.rerun()

if st.session_state.done:
    st.subheader("خلصت ✅")
    for d in st.session_state.done:
        st.write("✅", d)
