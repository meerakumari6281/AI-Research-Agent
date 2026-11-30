import re
from collections import Counter


STOP_WORDS = {
    "about", "above", "after", "again", "against", "also",
    "among", "because", "before", "being", "below", "between",
    "both", "could", "does", "doing", "during", "each", "from",
    "further", "have", "having", "into", "itself", "more",
    "most", "other", "over", "same", "some", "such", "than",
    "that", "their", "them", "then", "there", "these", "they",
    "this", "those", "through", "under", "until", "very",
    "what", "when", "where", "which", "while", "with", "would",
    "your", "will", "were", "been", "should", "using", "used",
    "from", "your", "ours", "ourselves", "into", "only", "many",
    "much", "make", "made", "like", "well", "however", "thus",
    "research", "study", "studies", "article", "website",
    "http", "https", "www", "com"
}


def clean_text(text):
    if not isinstance(text, str):
        return ""

    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_sentences(text):
    sentences = re.split(r"(?<=[.!?])\s+", text)

    return [
        sentence.strip()
        for sentence in sentences
        if len(sentence.split()) >= 7
    ]


def get_keywords(text, limit=12):
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())

    filtered_words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return Counter(filtered_words).most_common(limit)


def select_sentences(sentences, keywords, limit=5):
    selected = []

    keyword_list = [word for word, count in keywords]

    for sentence in sentences:
        lower_sentence = sentence.lower()

        score = sum(
            1 for word in keyword_list
            if word in lower_sentence
        )

        selected.append((score, sentence))

    selected.sort(key=lambda item: item[0], reverse=True)

    return [
        sentence for score, sentence in selected[:limit]
        if score > 0
    ]


def generate_research_analysis(topic, extracted_data):

    if isinstance(extracted_data, dict):
        results = extracted_data.get("results", [])
    elif isinstance(extracted_data, list):
        results = extracted_data
    else:
        results = []

    documents = []

    for item in results:

        content = clean_text(
            item.get("raw_content", "")
            or item.get("content", "")
        )

        if content:
            documents.append({
                "url": item.get("url", "Unknown"),
                "content": content[:20000]
            })

    if not documents:
        raise ValueError(
            "No readable extracted website content found."
        )

    all_text = " ".join(
        document["content"] for document in documents
    )

    keywords = get_keywords(all_text)

    sentences = extract_sentences(all_text)

    findings = select_sentences(
        sentences, keywords, 7
    )

    benefit_words = [
        "benefit", "improve", "increase", "support",
        "efficient", "advantage", "enhance", "help"
    ]

    challenge_words = [
        "challenge", "risk", "problem", "limitation",
        "privacy", "security", "bias", "difficulty",
        "concern", "ethical"
    ]

    application_words = [
        "application", "implement", "example",
        "practical", "education", "business",
        "healthcare", "industry", "technology"
    ]

    def find_category(words):

        matched = [
            sentence for sentence in sentences
            if any(word in sentence.lower() for word in words)
        ]

        return matched[:5]

    benefits = find_category(benefit_words)
    challenges = find_category(challenge_words)
    applications = find_category(application_words)

    report = []

    report.append(f"# Research Analysis: {topic}")

    report.append("\n## 1. Research Overview")

    report.append(
        f"This report analyzes {len(documents)} extracted "
        f"website sources related to '{topic}'. "
        f"The analysis uses keyword frequency and "
        f"sentence extraction from the supplied content."
    )

    report.append("\n## 2. Key Findings")

    if findings:
        for item in findings:
            report.append(f"- {item}")
    else:
        report.append("- Not enough readable findings.")

    report.append("\n## 3. Important Concepts")

    if keywords:
        for word, count in keywords[:10]:
            report.append(f"- {word.title()} (occurrences: {count})")
    else:
        report.append("- No important keywords identified.")

    report.append("\n## 4. Real-World Applications")

    if applications:
        for item in applications:
            report.append(f"- {item}")
    else:
        report.append("- No clear application examples identified.")

    report.append("\n## 5. Benefits")

    if benefits:
        for item in benefits:
            report.append(f"- {item}")
    else:
        report.append("- No explicit benefits identified.")

    report.append("\n## 6. Challenges and Limitations")

    if challenges:
        for item in challenges:
            report.append(f"- {item}")
    else:
        report.append("- No explicit challenges identified.")

    report.append("\n## 7. Comparison of Sources")

    for index, document in enumerate(documents, start=1):

        source_sentences = extract_sentences(
            document["content"]
        )

        source_keywords = get_keywords(
            document["content"], 5
        )

        report.append(f"\n### Source {index}")

        report.append(
            f"Important keywords: "
            f"{', '.join(word for word, count in source_keywords)}"
        )

        if source_sentences:
            report.append(source_sentences[0])

    report.append("\n## 8. Research Gaps")

    if not benefits:
        report.append("- More evidence about benefits is needed.")

    if not challenges:
        report.append("- More evidence about challenges is needed.")

    if not applications:
        report.append("- More practical examples are needed.")

    if benefits and challenges and applications:
        report.append(
            "- Further investigation can verify the findings "
            "and compare evidence across different contexts."
        )

    report.append("\n## 9. Future Scope")

    report.append(
        "- Investigate areas that received limited coverage "
        "in the collected sources."
    )

    report.append(
        "- Compare findings using additional reliable sources."
    )

    report.append(
        "- Conduct further research to validate the observations."
    )

    report.append("\n## 10. Final Conclusion")

    report.append(
        f"The collected information provides an overview "
        f"of {topic}. The findings, concepts and limitations "
        f"above are based on the extracted website content. "
        f"This is an automated text-analysis report and "
        f"requires human verification."
    )

    report.append("\n## 11. References")

    for index, document in enumerate(documents, start=1):
        report.append(
            f"- Source {index}: {document['url']}"
        )

    report.append(
        "\n---\n"
        "Report generated using Python-based research analysis. "
        "No external AI model was used."
    )

    return "\n".join(report)