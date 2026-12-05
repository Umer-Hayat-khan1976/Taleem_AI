from crewai.tools import tool


@tool("Concept Explanation Framework")
def concept_explanation_framework(topic: str, academic_level: str = "Beginner") -> str:
    """Create a structured teaching framework for a topic and learner level."""
    topic = (topic or "").strip()
    if not topic:
        return "A topic is required."
    level = (academic_level or "Beginner").strip()
    return (
        f"TEACHING FRAMEWORK: {topic}\n"
        f"Target level: {level}\n"
        "Use this structure in the lesson:\n"
        "1. Topic overview and why it matters\n"
        "2. Simple definition without unexplained jargon\n"
        "3. Prerequisites and key terminology\n"
        "4. Step-by-step explanation, moving from simple to advanced\n"
        "5. A practical example relevant to the learner\n"
        "6. Common misconceptions and how to avoid them\n"
        "7. Five key takeaways\n"
        "8. A short recap and three self-check questions\n"
        "Match the depth to the requested level and state uncertainty where relevant."
    )


@tool("Study Notes Generator")
def study_notes_generator(source_content: str, note_style: str = "Revision notes") -> str:
    """Convert supplied learning content into concise, structured revision notes."""
    content = (source_content or "").strip()
    if not content:
        return "No source content was supplied. Provide lesson text or a topic summary."
    paragraphs = [p.strip() for p in content.replace("\r", "").split("\n") if p.strip()]
    keywords = []
    for paragraph in paragraphs:
        for token in paragraph.replace(",", " ").replace(";", " ").split():
            cleaned = token.strip(" .:()[]{}")
            if len(cleaned) > 7 and cleaned[:1].isalpha():
                if cleaned.lower() not in [x.lower() for x in keywords]:
                    keywords.append(cleaned)
            if len(keywords) >= 12:
                break
        if len(keywords) >= 12:
            break
    excerpt = "\n".join(f"- {p[:350]}" for p in paragraphs[:14])
    return (
        f"{note_style.upper()}\n"
        f"Content sections detected: {len(paragraphs)}\n"
        f"Potential key terms: {', '.join(keywords) if keywords else 'Not detected'}\n\n"
        f"Source points:\n{excerpt}\n\n"
        "Use the source points above to create accurate headings, definitions, examples, "
        "and a short final recap. Do not add unsupported details."
    )
