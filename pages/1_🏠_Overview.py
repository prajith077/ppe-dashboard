import streamlit as st

st.set_page_config(page_title="Overview", layout="wide")

st.title("🦺 PPE Compliance Monitoring Dashboard")

st.markdown("""
### 📌 Project Overview

This dashboard is designed to **monitor Personal Protective Equipment (PPE) compliance** using a trained **YOLOv8 computer vision model**.

It helps to:
- 📷 Analyze live or recorded camera feeds  
- 🧠 Detect safety equipment like helmets, vests, masks, etc.  
- ⚠️ Identify safety violations in real time  
- 📊 Visualize analytics and compliance trends  
- 📝 Generate reports for safety monitoring  

---

### 🚀 How to Use This Dashboard

- **Overview**: You are here — project introduction and purpose  
- **Live View**: View camera feed with PPE detection  
- **Analytics**: See charts and Power BI dashboards  
- **Violations**: Review detected safety violations  
- **Reports**: Export and review compliance reports  
- **Settings**: Configure paths, model, and options  

---

### 🛠️ Technology Stack

- **YOLOv8** for PPE detection  
- **Python + Streamlit** for web dashboard  
- **OpenCV** for video processing  
- **Power BI** for advanced analytics  

---

### ✅ Goal

To improve **workplace safety** by automatically detecting PPE compliance and providing **clear visual insights** to supervisors and safety teams.
""")

st.info("👈 Use the left sidebar to navigate through the dashboard pages.")
