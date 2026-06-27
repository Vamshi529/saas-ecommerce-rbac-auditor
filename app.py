import streamlit as st
import pymysql

# 1. Page Config (Must be the very first line)
st.set_page_config(page_title="SaaS DB Guard", layout="wide")

st.title("🛡️ Enterprise Multi-Tenant Core & RBAC Auditor")
st.markdown("---")

# 2. Secure Database Gateway Tunnel Connection
def run_secure_query(query, params=None, is_update=False):
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="root",  # <-- Correct ga ila 'root' ani petti save chey
            database="saas_ecommerce_rbac",
            cursorclass=pymysql.cursors.DictCursor
        )
        with connection.cursor() as cursor:
            cursor.execute(query, params or ())
            if is_update:
                connection.commit()
                return "Transaction Executed Successfully!"
            return cursor.fetchall()
    except Exception as db_error:
        st.error(f"🔴 Relational Database Connection Error: {db_error}")
        return []
    finally:
        if 'connection' in locals() and connection.open:
            connection.close()

# 3. Sidebar Profile Switcher Simulation Panel
st.sidebar.subheader("🔑 Session Identity Configuration")
user_context = st.sidebar.selectbox("Select Active User Context:", [
    "1: Marketplace_Admin (Global Infrastructure Governance)",
    "2: alpha_owner (Vamshi Clothing Alpha Tenant Core)",
    "3: normal_buyer (Hyd Tech Mobiles Beta Customer)"
])

layout_col1, layout_col2 = st.columns(2)

with layout_col1:
    st.subheader("📦 Tenant Inventory Catalog Dashboard")
    if "1:" in user_context:
        products_data = run_secure_query("SELECT * FROM products;")
        st.info("Marketplace Admin View Mode: Reading Global Cross-Tenant Framework Repository.")
    elif "2:" in user_context:
        products_data = run_secure_query("SELECT * FROM products WHERE tenant_id = 1;")
        st.success("Tenant Owner Verified: Displaying Isolated Assets for Tenant ID: 1.")
    else:
        products_data = run_secure_query("SELECT * FROM products WHERE tenant_id = 2;")
        st.warning("Customer View Mode: Isolated Catalog Access Enforced for Tenant ID: 2.")
        
    if products_data:
        st.write(products_data)
    else:
        st.caption("No inventory data streams matched in this isolated zone.")

with layout_col2:
    st.subheader("🚨 Automated Security Price Modification Log Pipeline")
    audit_trail = run_secure_query("SELECT * FROM product_price_audit_log ORDER BY changed_at DESC;")
    if audit_trail:
        st.dataframe(audit_trail, use_container_width=True)
    else:
        st.info("No pricing manipulation logs registered by database triggers yet.")