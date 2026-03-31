"""
Reddit Story Generator using Ollama (local LLM)
"""
import ollama


def generate_story(
    story_type: str = "AITA",
    tone: str = "dramatic",
    length: str = "short",
    model: str = "phi3:mini"
) -> dict:
    """
    Generate a Reddit-style story using local Ollama model.

    Args:
        story_type: Type of story (AITA, TIFU, relationship_advice, nosleep, etc.)
        tone: Tone of the story (dramatic, funny, wholesome, scary)
        length: Story length (short=30s, medium=45s, long=60s)
        model: Ollama model to use

    Returns:
        dict with 'title' and 'story' keys
    """
    length_guidance = {
        "short": "50-80 words (about 30 seconds when read aloud)",
        "medium": "80-120 words (about 45 seconds when read aloud)",
        "long": "120-160 words (about 60 seconds when read aloud)"
    }

    subreddit_map = {
        "AITA": "r/AmItheAsshole",
        "TIFU": "r/tifu",
        "relationship_advice": "r/relationship_advice",
        "nosleep": "r/nosleep",
        "petty_revenge": "r/pettyrevenge",
        "malicious_compliance": "r/MaliciousCompliance"
    }

    subreddit = subreddit_map.get(story_type, "r/AmItheAsshole")

    prompt = f"""Generate a fictional {subreddit} Reddit story for a YouTube Short.

Requirements:
- Story type: {story_type}
- Tone: {tone}
- Length: {length_guidance.get(length, length_guidance["short"])}
- Write in first person
- Make it engaging and hook the viewer in the first sentence
- Include a twist or satisfying conclusion
- Keep sentences short and punchy for TTS narration
- Do NOT include "Edit:", "Update:", or meta-commentary

Return your response in this exact format:
TITLE: [A catchy Reddit-style title]
STORY: [The story content]"""

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    response_text = response['message']['content']

    # Parse the response
    lines = response_text.strip().split('\n')
    title = ""
    story = ""

    for i, line in enumerate(lines):
        if line.startswith("TITLE:"):
            title = line.replace("TITLE:", "").strip()
        elif line.startswith("STORY:"):
            story = '\n'.join(lines[i:]).replace("STORY:", "").strip()
            break

    # Fallback if parsing fails
    if not title or not story:
        title = "Reddit Story"
        story = response_text.strip()

    return {
        "title": title,
        "story": story
    }


if __name__ == "__main__":
    print("Testing story generator with Ollama...")
    print("Make sure Ollama is running: ollama serve")
    print("And model is downloaded: ollama pull phi3:mini")
    print()

    result = generate_story(
        story_type="AITA",
        tone="dramatic",
        length="short"
    )
    print(f"Title: {result['title']}\n")
    print(f"Story: {result['story']}")
