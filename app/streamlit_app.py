# import sys
# import os

# # Add project root to Python path
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# import streamlit as st
# import sqlite3
# import pandas as pd
# from datetime import datetime

# st.set_page_config(page_title="AssistFlow AI", layout="wide")

# DB_PATH = "assistflow.db"


# # ------------------------------
# # DATABASE
# # ------------------------------

# def get_connection():
#     return sqlite3.connect(DB_PATH)


# def fetch_tickets():
#     conn = get_connection()
#     df = pd.read_sql("SELECT * FROM tickets ORDER BY id DESC", conn)
#     conn.close()
#     return df


# # ------------------------------
# # SIDEBAR
# # ------------------------------

# st.sidebar.title("🧠 AssistFlow AI")

# page = st.sidebar.radio(
#     "Navigation",
#     ["Inbox", "AI Queue", "Human Queue", "Dashboard"]
# )

# tickets_df = fetch_tickets()

# st.sidebar.markdown("---")
# st.sidebar.metric(
#     "Unresolved Tickets",
#     len(tickets_df[tickets_df["status"] != "RESOLVED"])
# )


# # ------------------------------
# # METRICS BAR
# # ------------------------------

# def render_metrics(df):
#     total = len(df)
#     critical = len(df[df["predicted_priority"] == "critical"])
#     breached = len(df[df["sla_status"] == "BREACHED"])
#     human = len(df[df["handler"] == "HUMAN"])

#     col1, col2, col3, col4 = st.columns(4)
#     col1.metric("📦 Total", total)
#     col2.metric("🔴 Critical", critical)
#     col3.metric("🚨 Breached", breached)
#     col4.metric("👤 Human", human)


# # =========================================================
# # INBOX
# # =========================================================

# if page == "Inbox":

#     st.title("📬 Ticket Inbox")
#     render_metrics(tickets_df)
#     st.markdown("---")

#     for _, row in tickets_df.iterrows():

#         with st.expander(f"Ticket {row['id']} | {row['status']}"):

#             st.write("### Subject")
#             st.write(row.get("subject"))

#             st.write("### Body")
#             st.write(row.get("body"))

#             st.write("### Priority")
#             st.write(row.get("predicted_priority"))

#             st.write("### SLA Status")
#             st.write(row.get("sla_status"))

#             st.write("### Handler")
#             st.write(row.get("handler"))

#             if row["status"] != "RESOLVED":

#                 if st.button("⚙️ Process Ticket", key=f"process_{row['id']}"):

#                     from ml.workflow.orchestrator import WorkflowOrchestrator
#                     orchestrator = WorkflowOrchestrator()
#                     orchestrator.process_ticket(row["id"], row["body"])

#                     st.success("Ticket Processed")
#                     st.rerun()


# # =========================================================
# # AI QUEUE
# # =========================================================

# elif page == "AI Queue":

#     st.title("🤖 AI Handled Tickets")

#     ai_df = tickets_df[tickets_df["handler"] == "AI"]

#     if ai_df.empty:
#         st.info("No AI handled tickets yet.")
#     else:
#         for _, row in ai_df.iterrows():

#             with st.expander(f"Ticket {row['id']} | {row.get('state','UNKNOWN')}"):

#                 st.write("### Subject")
#                 st.write(row.get("subject"))

#                 st.write("### Body")
#                 st.write(row.get("body"))

#                 st.write("### Queue")
#                 st.write(row.get("predicted_queue"))

#                 st.write("### Priority")
#                 st.write(row.get("predicted_priority"))

#                 st.success("🤖 AI Draft Sent To Customer")
#                 st.write(row.get("ai_draft_response", "No draft available"))


# # =========================================================
# # HUMAN QUEUE
# # =========================================================

# elif page == "Human Queue":

#     st.title("👤 Human Review Required")

#     human_df = tickets_df[tickets_df["handler"] == "HUMAN"]

#     if human_df.empty:
#         st.info("No tickets pending human review.")
#     else:
#         for _, row in human_df.iterrows():

#             with st.expander(f"Ticket {row['id']} | {row.get('state','UNKNOWN')}"):

#                 st.write("### Subject")
#                 st.write(row.get("subject"))

#                 st.write("### Body")
#                 st.write(row.get("body"))

#                 st.markdown("---")

#                 st.write("### 📌 AI Summary For Human")
#                 st.info(row.get("human_summary", "No summary available"))

#                 st.write("### 💡 Suggested Solution")
#                 st.write(row.get("human_suggested_solution", "No solution available"))

#                 st.markdown("---")

#                 human_reply = st.text_area(
#                     "Edit / Approve Final Response",
#                     value=row.get("final_response", ""),
#                     key=f"reply_{row['id']}"
#                 )

#                 col1, col2 = st.columns(2)

#                 with col1:
#                     if st.button("✅ Send & Resolve", key=f"resolve_{row['id']}"):

#                         conn = get_connection()
#                         cursor = conn.cursor()

#                         cursor.execute("""
#                             UPDATE tickets
#                             SET status='RESOLVED',
#                                 state='RESOLVED',
#                                 final_response=?,
#                                 resolved_at=CURRENT_TIMESTAMP
#                             WHERE id=?
#                         """, (human_reply, row["id"]))

#                         conn.commit()
#                         conn.close()

#                         st.success("Ticket Resolved")
#                         st.rerun()

#                 with col2:
#                     if st.button("🚨 Escalate", key=f"escalate_{row['id']}"):

#                         conn = get_connection()
#                         cursor = conn.cursor()

#                         cursor.execute("""
#                             UPDATE tickets
#                             SET state='ESCALATED'
#                             WHERE id=?
#                         """, (row["id"],))

#                         conn.commit()
#                         conn.close()

#                         st.warning("Ticket Escalated")
#                         st.rerun()


# # =========================================================
# # DASHBOARD
# # =========================================================

# elif page == "Dashboard":

#     st.title("📊 System Dashboard")
#     render_metrics(tickets_df)
#     st.markdown("---")

#     if "predicted_priority" in tickets_df.columns:
#         st.subheader("Priority Distribution")
#         st.bar_chart(tickets_df["predicted_priority"].value_counts())

#     if "handler" in tickets_df.columns:
#         st.subheader("Handler Distribution")
#         st.bar_chart(tickets_df["handler"].value_counts())



import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="AssistFlow AI", layout="wide")

DB_PATH = "assistflow.db"


# =========================================================
# DATABASE
# =========================================================

def get_connection():
    return sqlite3.connect(DB_PATH)


def fetch_tickets():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM tickets ORDER BY id DESC", conn)
    conn.close()
    return df


# =========================================================
# FILTER FUNCTION
# =========================================================

def apply_filters(df):

    if df.empty:
        return df

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        priority_filter = st.selectbox(
            "Priority",
            ["All"] + sorted(df["predicted_priority"].dropna().unique().tolist())
        )

    with col2:
        sla_filter = st.selectbox(
            "SLA Status",
            ["All"] + sorted(df["sla_status"].dropna().unique().tolist())
        )

    with col3:
        queue_filter = st.selectbox(
            "Queue",
            ["All"] + sorted(df["predicted_queue"].dropna().unique().tolist())
        )

    with col4:
        state_filter = st.selectbox(
            "State",
            ["All"] + sorted(df["state"].dropna().unique().tolist())
        )

    search_query = st.text_input("🔎 Search (Subject or Body)")

    if priority_filter != "All":
        df = df[df["predicted_priority"] == priority_filter]

    if sla_filter != "All":
        df = df[df["sla_status"] == sla_filter]

    if queue_filter != "All":
        df = df[df["predicted_queue"] == queue_filter]

    if state_filter != "All":
        df = df[df["state"] == state_filter]

    if search_query:
        df = df[
            df["subject"].str.contains(search_query, case=False, na=False) |
            df["body"].str.contains(search_query, case=False, na=False)
        ]

    return df


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🧠 AssistFlow AI")

page = st.sidebar.radio(
    "Navigation",
    ["Inbox", "AI Queue", "Human Queue", "Dashboard"]
)

tickets_df = fetch_tickets()

st.sidebar.markdown("---")
st.sidebar.metric(
    "Unresolved Tickets",
    len(tickets_df[tickets_df["status"] != "RESOLVED"])
)


# =========================================================
# METRICS BAR
# =========================================================

def render_metrics(df):
    total = len(df)
    critical = len(df[df["predicted_priority"] == "critical"])
    breached = len(df[df["sla_status"] == "BREACHED"])
    human = len(df[df["handler"] == "HUMAN"])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📦 Total", total)
    col2.metric("🔴 Critical", critical)
    col3.metric("🚨 Breached", breached)
    col4.metric("👤 Human", human)


# =========================================================
# INBOX
# =========================================================

if page == "Inbox":

    st.title("📬 Ticket Inbox")
    render_metrics(tickets_df)
    st.markdown("---")

    filtered_df = apply_filters(tickets_df)

    for _, row in filtered_df.iterrows():

        with st.expander(f"Ticket {row['id']} | {row['status']}"):

            st.write("### Subject")
            st.write(row.get("subject"))

            st.write("### Body")
            st.write(row.get("body"))

            st.write("### Priority")
            st.write(row.get("predicted_priority"))

            st.write("### SLA Status")
            st.write(row.get("sla_status"))

            st.write("### Handler")
            st.write(row.get("handler"))

            if row["status"] != "RESOLVED":

                if st.button("⚙️ Process Ticket", key=f"process_{row['id']}"):

                    from ml.workflow.orchestrator import WorkflowOrchestrator
                    orchestrator = WorkflowOrchestrator()
                    orchestrator.process_ticket(row["id"], row["body"])

                    st.success("Ticket Processed")
                    st.rerun()


# =========================================================
# AI QUEUE
# =========================================================

elif page == "AI Queue":

    st.title("🤖 AI Handled Tickets")

    ai_df = tickets_df[tickets_df["handler"] == "AI"]
    ai_df = apply_filters(ai_df)

    if ai_df.empty:
        st.info("No AI handled tickets yet.")
    else:
        for _, row in ai_df.iterrows():

            with st.expander(f"Ticket {row['id']} | {row.get('state','UNKNOWN')}"):

                st.write("### Subject")
                st.write(row.get("subject"))

                st.write("### Body")
                st.write(row.get("body"))

                st.write("### Queue")
                st.write(row.get("predicted_queue"))

                st.write("### Priority")
                st.write(row.get("predicted_priority"))

                st.success("🤖 AI Draft Sent To Customer")
                st.write(row.get("ai_draft_response", "No draft available"))


# =========================================================
# HUMAN QUEUE
# =========================================================

elif page == "Human Queue":

    st.title("👤 Human Review Required")

    human_df = tickets_df[tickets_df["handler"] == "HUMAN"]
    human_df = apply_filters(human_df)

    if human_df.empty:
        st.info("No tickets pending human review.")
    else:
        for _, row in human_df.iterrows():

            with st.expander(f"Ticket {row['id']} | {row.get('state','UNKNOWN')}"):

                st.write("### Subject")
                st.write(row.get("subject"))

                st.write("### Body")
                st.write(row.get("body"))

                st.markdown("---")

                st.write("### 📌 AI Summary For Human")
                st.info(row.get("human_summary", "No summary available"))

                st.write("### 💡 Suggested Solution")
                st.write(row.get("human_suggested_solution", "No solution available"))

                st.markdown("---")

                human_reply = st.text_area(
                    "Edit / Approve Final Response",
                    value=row.get("final_response", ""),
                    key=f"reply_{row['id']}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("✅ Send & Resolve", key=f"resolve_{row['id']}"):

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute("""
                            UPDATE tickets
                            SET status='RESOLVED',
                                state='RESOLVED',
                                final_response=?
                            WHERE id=?
                        """, (human_reply, row["id"]))

                        conn.commit()
                        conn.close()

                        st.success("Ticket Resolved")
                        st.rerun()

                with col2:
                    if st.button("🚨 Escalate", key=f"escalate_{row['id']}"):

                        conn = get_connection()
                        cursor = conn.cursor()

                        cursor.execute("""
                            UPDATE tickets
                            SET state='ESCALATED'
                            WHERE id=?
                        """, (row["id"],))

                        conn.commit()
                        conn.close()

                        st.warning("Ticket Escalated")
                        st.rerun()


# =========================================================
# DASHBOARD
# =========================================================

elif page == "Dashboard":

    st.title("📊 System Dashboard")
    render_metrics(tickets_df)
    st.markdown("---")

    if "predicted_priority" in tickets_df.columns:
        st.subheader("Priority Distribution")
        st.bar_chart(tickets_df["predicted_priority"].value_counts())

    if "handler" in tickets_df.columns:
        st.subheader("Handler Distribution")
        st.bar_chart(tickets_df["handler"].value_counts())