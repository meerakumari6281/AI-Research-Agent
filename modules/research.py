import streamlit as st

from services.history_service import save_research

from services.search_service import search_web
from services.extraction_service import extract_web_content

from services.ai_service import generate_research_analysis
from services.report_service import generate_pdf_report


def render_research():

    st.title("AI Web Research")

    st.write(
        "Search the internet, collect sources, "
        "extract website content and generate research reports."
    )

    # Initialize session state
    if "search_data" not in st.session_state:
        st.session_state["search_data"] = None

    if "search_query" not in st.session_state:
        st.session_state["search_query"] = ""

    if "extraction_data" not in st.session_state:
        st.session_state["extraction_data"] = None

    if "ai_analysis" not in st.session_state:
        st.session_state["ai_analysis"] = None

    # =================================
    # STEP 1: WEB SEARCH
    # =================================

    st.subheader("Search the Web")

    query = st.text_input(
        "Enter your research question",
        placeholder="Applications of AI in Education"
    )

    if st.button("Search the Web", type="primary"):

        if not query.strip():

            st.warning("Please enter a research question.")

        else:

            try:

                with st.spinner("Searching the internet..."):

                    data = search_web(query)

                st.session_state["search_data"] = data
                st.session_state["search_query"] = query

                st.session_state["extraction_data"] = None
                st.session_state["ai_analysis"] = None

                st.success("Web search completed successfully!")

            except Exception as error:

                st.error(f"Search error: {error}")

    # =================================
    # STEP 2: DISPLAY SEARCH RESULTS
    # =================================

    data = st.session_state.get("search_data")

    if data:

        st.divider()

        st.subheader("Research Overview")

        answer = data.get("answer")

        if answer:
            st.write(answer)

        results = data.get("results", [])

        st.subheader("Research Sources")

        st.write(f"Sources found: {len(results)}")

        for index, result in enumerate(results, start=1):

            with st.expander(
                f"{index}. {result.get('title', 'Untitled')}"
            ):

                st.write(result.get("content", ""))

                st.write(
                    f"Relevance: {result.get('score', 0):.2f}"
                )

                url = result.get("url", "")

                if url:
                    st.markdown(
                        f"[Open Source Website]({url})"
                    )

        # =================================
        # STEP 3: WEBSITE EXTRACTION
        # =================================

        st.divider()

        st.subheader("Extract Website Content")

        if st.button("Extract Website Content"):

            urls = [
                result.get("url")
                for result in results
                if result.get("url")
            ]

            if not urls:

                st.warning("No website URLs were found.")

            else:

                try:

                    with st.spinner(
                        "Extracting website information..."
                    ):

                        extracted_data = extract_web_content(urls)

                    st.session_state["extraction_data"] = extracted_data
                    st.session_state["ai_analysis"] = None

                    st.success(
                        "Website extraction completed successfully!"
                    )

                except Exception as error:

                    st.error(f"Extraction error: {error}")

        # =================================
        # STEP 4: DISPLAY EXTRACTED CONTENT
        # =================================

        extracted_data = st.session_state.get(
            "extraction_data"
        )

        if extracted_data:

            st.divider()

            st.subheader("Extracted Website Information")

            extracted_results = extracted_data.get(
                "results", []
            )

            st.write(
                f"Successfully extracted: {len(extracted_results)}"
            )

            for index, item in enumerate(
                extracted_results, start=1
            ):

                with st.expander(
                    f"Extracted Source {index}"
                ):

                    st.markdown(
                        f"**Website:** {item.get('url', 'Unknown')}"
                    )

                    content = item.get("raw_content", "")

                    if content:
                        st.write(content)
                    else:
                        st.warning(
                            "No readable content was returned."
                        )

            failed_results = extracted_data.get(
                "failed_results", []
            )

            if failed_results:

                st.warning(
                    f"{len(failed_results)} website(s) "
                    "could not be extracted."
                )

                for failed in failed_results:

                    st.write(
                        f"{failed.get('url', 'Unknown URL')}: "
                        f"{failed.get('error', 'Unknown error')}"
                    )

            # =================================
            # STEP 5: PYTHON RESEARCH ANALYSIS
            # =================================

            st.divider()

            st.subheader("Research Analysis")

            st.write(
                "Analyze extracted website information "
                "using Python-based text analysis."
            )

            if st.button(
                "Generate Research Analysis",
                type="primary"
            ):

                try:

                    with st.spinner(
                        "Analyzing research information..."
                    ):

                        topic = st.session_state.get(
                            "search_query",
                            "General Research"
                        )

                        analysis = generate_research_analysis(
                            topic,
                            extracted_data
                        )

                        st.session_state["ai_analysis"] = analysis

                        save_research(topic, analysis)

                    st.success(
                        "Research saved successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Analysis failed: {error}"
                    )

            # =================================
            # STEP 6: DISPLAY RESEARCH REPORT
            # =================================

            analysis = st.session_state.get(
                "ai_analysis"
            )

            if analysis:

                st.divider()

                st.subheader("Research Analysis Report")

                st.markdown(analysis)

                # =================================
                # STEP 7: DOWNLOAD PDF REPORT
                # =================================

                st.divider()

                st.subheader("Download Research Report")

                try:

                    pdf_data = generate_pdf_report(
                        st.session_state.get(
                            "search_query",
                            "Research Report"
                        ),
                        analysis
                    )

                    st.download_button(
                        label="Download Research Report (PDF)",
                        data=pdf_data,
                        file_name="research_report.pdf",
                        mime="application/pdf",
                        type="primary"
                    )

                except Exception as error:

                    st.error(
                        f"PDF generation failed: {error}"
                    )