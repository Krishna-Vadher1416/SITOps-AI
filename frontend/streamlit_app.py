import requests
import streamlit as st


# ============================================================
# Configuration
# ============================================================

BACKEND_URL = "http://127.0.0.1:8000"


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="SITOps AI",
    page_icon="S",
    layout="wide",
)


# ============================================================
# Custom Styling
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0;
    }

    .subtitle {
        font-size: 1.05rem;
        color: #777;
        margin-top: 0;
        margin-bottom: 1.5rem;
    }

    .metric-card {
        padding: 1rem;
        border-radius: 0.7rem;
        border: 1px solid #444;
        background-color: rgba(255,255,255,0.03);
    }

    .source-box {
        padding: 0.75rem;
        border-left: 4px solid #4CAF50;
        background-color: rgba(255,255,255,0.04);
        margin-bottom: 0.5rem;
        border-radius: 0.25rem;
    }

    .critical {
        color: #ff4b4b;
        font-weight: 700;
    }

    .success-text {
        color: #21c55d;
        font-weight: 700;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# Session State
# ============================================================

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []
# ============================================================
# Backend Helpers
# ============================================================

def check_backend():
    """Check whether the FastAPI backend is online."""

    try:
        response = requests.get(
            f"{BACKEND_URL}/health",
            timeout=3,
        )

        return response.status_code == 200

    except requests.RequestException:
        return False



def get_incident(incident_id):
    """Retrieve an incident from the FastAPI backend."""

    try:
        response = requests.get(
            f"{BACKEND_URL}/api/incidents/{incident_id}",
            timeout=5,
        )

        if response.status_code == 200:
            return response.json()

        if response.status_code == 404:
            return None

        return {
            "error": f"Backend returned HTTP {response.status_code}"
        }

    except requests.RequestException as exc:
        return {
            "error": str(exc)
        }


def get_asset(asset_id):
    """Retrieve an infrastructure asset."""

    try:
        response = requests.get(
            f"{BACKEND_URL}/api/assets/{asset_id}",
            timeout=5,
        )

        if response.status_code == 200:
            return response.json()

        if response.status_code == 404:
            return None

        return {
            "error": f"Backend returned HTTP {response.status_code}"
        }

    except requests.RequestException as exc:
        return {
            "error": str(exc)
        }


def search_policy(query):
    """Search enterprise policies through the RAG API."""

    try:
        response = requests.get(
            f"{BACKEND_URL}/api/policies/search",
            params={"query": query},
            timeout=10,
        )

        if response.status_code == 200:
            return response.json()

        return {
            "error": f"Backend returned HTTP {response.status_code}"
        }

    except requests.RequestException as exc:
        return {
            "error": str(exc)
        }

def chat_with_agent(message):
    """Send a natural-language question to the Agentic AI backend."""

    try:
        response = requests.post(
            f"{BACKEND_URL}/api/chat",
            json={
                "message": message,
            },
            timeout=120,
        )

        if response.status_code == 200:
            return response.json()

        return {
            "error": (
                f"Backend returned HTTP "
                f"{response.status_code}: "
                f"{response.text}"
            )
        }

    except requests.RequestException as exc:
        return {
            "error": str(exc)
        }
# ============================================================
# Header
# ============================================================

st.markdown(
    '<div class="main-title">SITOps AI</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    "Agentic RAG-powered IT Operations Copilot"
    "</div>",
    unsafe_allow_html=True,
)


# ============================================================
# Backend Status
# ============================================================

backend_online = check_backend()

if backend_online:
    st.success("Backend connected")
else:
    st.error(
        "Backend unavailable. Start FastAPI with: "
        "`uvicorn app.api.main:app --reload`"
    )


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("SITOps AI")

    st.markdown(
        """
        **Operations Copilot**

        Ask questions about:

        - 🚨 Incidents
        - 🖥️ Infrastructure assets
        - 📄 Company policies
        - 🔧 Operational procedures
        """
    )

    st.divider()

    st.subheader("Backend")

    st.code(
        BACKEND_URL,
        language="text",
    )

    if backend_online:
        st.success("API Online")
    else:
        st.error("API Offline")

    st.divider()

    # --------------------------------------------------
    # Audit History
    # --------------------------------------------------

    st.subheader("Audit History")

    if st.button(
        "View Recent Activity",
        use_container_width=True,
    ):

        try:

            audit_response = requests.get(
                f"{BACKEND_URL}/api/audit",
                params={"limit": 20},
                timeout=5,
            )

            if audit_response.status_code == 200:

                audit_data = audit_response.json()

                logs = audit_data.get(
                    "logs",
                    [],
                )

                if not logs:

                    st.info(
                        "No audit activity found."
                    )

                else:

                    for log in logs:

                        with st.expander(
                            f"#{log['id']} — "
                            f"{log['question'][:45]}"
                        ):

                            st.caption(
                                f"Timestamp: "
                                f"{log['timestamp']}"
                            )

                            st.markdown(
                                "**Question**"
                            )

                            st.write(
                                log["question"]
                            )

                            st.markdown(
                                "**Answer**"
                            )

                            st.write(
                                log["answer"]
                            )

                            if log.get("tools_used"):

                                st.markdown(
                                    "**Tools Used**"
                                )

                                for tool in log[
                                    "tools_used"
                                ]:

                                    st.code(
                                        tool
                                    )

                            if log.get("sources"):

                                st.markdown(
                                    "**Sources**"
                                )

                                for source in log[
                                    "sources"
                                ]:

                                    st.caption(
                                        source
                                    )

            else:

                st.error(
                    "Unable to retrieve audit logs."
                )

        except requests.RequestException:

            st.error(
                "Could not connect to audit API."
            )

    st.divider()

    if st.button(
        "Clear Chat",
        use_container_width=True,
    ):


        st.session_state.chat_messages = []

        st.rerun()
# ============================================================
# Main Navigation
# ============================================================

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Dashboard",
        "Incident Lookup",
        "Asset Lookup",
        "Policy Search",
    ]
)


# ============================================================
# Dashboard
# ============================================================

with tab1:

    st.subheader("Operations Dashboard")

    st.write(
        "Use SITOps AI to investigate incidents, inspect "
        "infrastructure assets, retrieve approved policies, "
        "and interact with the Agentic AI operations copilot."
    )

    st.divider()

    # ========================================================
    # AI COPILOT
    # ========================================================

    st.subheader("🤖 Ask SITOps AI")

    st.write(
        "Ask a natural-language question about incidents, "
        "infrastructure assets, company policies, or "
        "operational procedures."
    )

    # Display previous conversation
    for message in st.session_state.chat_messages:

        with st.chat_message(message["role"]):

            st.markdown(
                message["content"]
            )

            # Display metadata for assistant responses
            if (
                message["role"] == "assistant"
                and message.get("tools_used")
            ):

                with st.expander(
                    "🔧 Agent Execution Details"
                ):

                    st.markdown("**Tools Used**")

                    for tool in message["tools_used"]:

                        st.code(
                            tool,
                            language="text",
                        )

                    if message.get("sources"):

                        st.markdown("**Sources**")

                        for source in message["sources"]:

                            st.caption(source)

    # Chat input
    user_question = st.chat_input(
        "Ask SITOps AI... "
        "Example: Check incident INC-1001 and tell me "
        "what response is required according to company policy."
    )

    if user_question:

        if not backend_online:

            st.error(
                "FastAPI backend is offline."
            )

        else:

            # Add user message
            st.session_state.chat_messages.append(
                {
                    "role": "user",
                    "content": user_question,
                }
            )

            with st.chat_message("user"):

                st.markdown(
                    user_question
                )

            # Call Agentic backend
            with st.chat_message("assistant"):

                with st.spinner(
                    "SITOps AI is investigating..."
                ):

                    result = chat_with_agent(
                        user_question
                    )

                if "error" in result:

                    st.error(
                        result["error"]
                    )

                else:

                    answer = result.get(
                        "answer",
                        "No answer returned.",
                    )

                    tools_used = result.get(
                        "tools_used",
                        [],
                    )

                    sources = result.get(
                        "sources",
                        [],
                    )

                    # Display answer
                    st.markdown(answer)

                    # Display agent execution
                    if tools_used or sources:

                        with st.expander(
                            "🔧 Agent Execution Details"
                        ):

                            if tools_used:

                                st.markdown(
                                    "**Tools Used**"
                                )

                                for tool in tools_used:

                                    st.code(
                                        tool,
                                        language="text",
                                    )

                            if sources:

                                st.markdown(
                                    "**Sources**"
                                )

                                for source in sources:

                                    st.caption(
                                        source
                                    )

                    # Save assistant response
                    st.session_state.chat_messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "tools_used": tools_used,
                            "sources": sources,
                        }
                    )

    st.divider()

    # ========================================================
    # SYSTEM STATUS
    # ========================================================

    st.subheader("System Status")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            label="Incident Management",
            value="ONLINE",
        )

    with col2:

        st.metric(
            label="Asset Inventory",
            value="ONLINE",
        )

    with col3:

        st.metric(
            label="Policy RAG",
            value="ONLINE",
        )

    st.divider()

    # ========================================================
    # Quick Actions
    # ========================================================

    st.subheader("Quick Actions")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.info(
            "Investigate incidents and generate "
            "response recommendations."
        )

    with col2:

        st.info(
            "Check infrastructure asset status, "
            "ownership, and criticality."
        )

    with col3:

        st.info(
            "Retrieve approved enterprise policies "
            "using natural-language questions."
        )

    st.divider()

    # ========================================================
    # Example Queries
    # ========================================================

    st.subheader("Example Agentic Queries")

    st.code(
        """
Check incident INC-1001 and tell me what response
is required according to company policy.

What is the status of asset SRV-204?

What information should be documented for a
critical incident?

Who approves a purchase worth INR 35,000?

What should the operations team do about INC-1001?
""",
        language="text",
    )
# ============================================================
# Incident Lookup
# ============================================================

with tab2:

    st.subheader("Incident Investigation")

    st.write(
        "Retrieve operational incident information "
        "from the incident management system."
    )

    incident_id = st.text_input(
        "Incident ID",
        placeholder="Example: INC-1001",
    )

    if st.button(
        "Lookup Incident",
        type="primary",
        use_container_width=False,
    ):

        if not incident_id.strip():

            st.warning("Please enter an incident ID.")

        elif not backend_online:

            st.error("FastAPI backend is offline.")

        else:

            with st.spinner("Retrieving incident..."):

                incident = get_incident(
                    incident_id.strip()
                )

            if incident is None:

                st.error(
                    f"Incident {incident_id} was not found."
                )

            elif "error" in incident:

                st.error(incident["error"])

            else:

                st.success("Incident found.")

                st.divider()

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Incident ID",
                        incident.get("incident_id", "N/A"),
                    )

                with col2:
                    st.metric(
                        "Severity",
                        incident.get("severity", "N/A"),
                    )

                with col3:
                    st.metric(
                        "Status",
                        incident.get("status", "N/A"),
                    )

                st.divider()

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("### Incident Details")

                    st.write(
                        f"**Title:** "
                        f"{incident.get('title', 'N/A')}"
                    )

                    st.write(
                        f"**Service:** "
                        f"{incident.get('service', 'N/A')}"
                    )

                    st.write(
                        f"**Owner:** "
                        f"{incident.get('owner', 'N/A')}"
                    )

                with col2:

                    st.markdown("### Description")

                    st.write(
                        incident.get(
                            "description",
                            "No description available.",
                        )
                    )


# ============================================================
# Asset Lookup
# ============================================================

with tab3:

    st.subheader("Infrastructure Asset Lookup")

    st.write(
        "Inspect infrastructure assets and determine "
        "their current operational status."
    )

    asset_id = st.text_input(
        "Asset ID",
        placeholder="Example: SRV-204",
    )

    if st.button(
        "Lookup Asset",
        type="primary",
        use_container_width=False,
    ):

        if not asset_id.strip():

            st.warning("Please enter an asset ID.")

        elif not backend_online:

            st.error("FastAPI backend is offline.")

        else:

            with st.spinner("Retrieving asset..."):

                asset = get_asset(
                    asset_id.strip()
                )

            if asset is None:

                st.error(
                    f"Asset {asset_id} was not found."
                )

            elif "error" in asset:

                st.error(asset["error"])

            else:

                st.success("Asset found.")

                st.divider()

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Asset ID",
                        asset.get("asset_id", "N/A"),
                    )

                with col2:
                    st.metric(
                        "Status",
                        asset.get("status", "N/A"),
                    )

                with col3:
                    st.metric(
                        "Criticality",
                        asset.get("criticality", "N/A"),
                    )

                st.divider()

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("### Asset Details")

                    st.write(
                        f"**Asset Type:** "
                        f"{asset.get('asset_type', 'N/A')}"
                    )

                    st.write(
                        f"**Location:** "
                        f"{asset.get('location', 'N/A')}"
                    )

                with col2:

                    st.markdown("### Ownership")

                    st.write(
                        f"**Owner:** "
                        f"{asset.get('owner', 'N/A')}"
                    )


# ============================================================
# Policy Search
# ============================================================

with tab4:

    st.subheader("Enterprise Policy Search")

    st.write(
        "Search approved company policies using "
        "natural-language questions."
    )

    policy_query = st.text_area(
        "Policy Question",
        placeholder=(
            "Example: Who approves a purchase "
            "worth INR 35,000?"
        ),
        height=100,
    )

    if st.button(
        "Search Policy",
        type="primary",
        use_container_width=False,
    ):

        if not policy_query.strip():

            st.warning("Please enter a policy question.")

        elif not backend_online:

            st.error("FastAPI backend is offline.")

        else:

            with st.spinner("Searching enterprise policies..."):

                result = search_policy(
                    policy_query.strip()
                )

            if "error" in result:

                st.error(result["error"])

            else:

                st.success("Policy information retrieved.")

                st.divider()

                st.markdown("### Search Query")

                st.write(
                    result.get(
                        "query",
                        policy_query,
                    )
                )

                st.markdown("### Retrieved Policy Information")

                policy_results = result.get(
                    "results",
                    "",
                )

                if policy_results:

                    st.markdown(
                        f"""
                        <div class="source-box">
                        {policy_results.replace(chr(10), "<br>")}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                else:

                    st.warning(
                        "No relevant policy information was found."
                    )

                st.caption(
                    "Source: Approved enterprise policy documents"
                )


# ============================================================
# Footer
# ============================================================

st.divider()

st.caption(
    "SITOps AI | Agentic RAG-powered IT Operations Copilot"
)