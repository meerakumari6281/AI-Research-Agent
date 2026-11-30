import streamlit as st


def render_dashboard():

    # Application heading
    st.title("AI Research Agent")

    st.write(
        "Your intelligent assistant for researching "
        "topics, analyzing information and generating reports."
    )

    st.divider()

    # Research input section
    st.subheader("Start New Research")

    topic = st.text_input(
        "Enter your research topic",
        placeholder="Example: Applications of AI in Education"
    )

    research_type = st.selectbox(
        "Select Research Category",
        [
            "General Research",
            "Technology",
            "Education",
            "Science",
            "Business",
            "Healthcare"
        ]
    )

    depth = st.selectbox(
        "Research Depth",
        [
            "Basic",
            "Intermediate",
            "Detailed"
        ]
    )

    if st.button("Start Research", type="primary"):

        if topic.strip():

            st.session_state["research_topic"] = topic
            st.session_state["research_type"] = research_type
            st.session_state["research_depth"] = depth

            st.success("Research topic submitted successfully!")

            st.info(
                "Your research dashboard is ready. "
                "The web search and AI analysis features "
                "will be connected in the next development phases."
            )

        else:
            st.warning("Please enter a research topic first.")

    st.divider()

    # Dashboard information
    st.subheader("Research Workspace")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Research Projects", "0")

    with col2:
        st.metric("Reports Generated", "0")

    with col3:
        st.metric("Sources Collected", "0")

    st.divider()

    st.caption(
        "AI Research Agent | Research smarter, learn faster."
    )