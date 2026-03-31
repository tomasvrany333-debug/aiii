"""
Text-to-Speech Generator using gTTS (free)
"""
from gtts import gTTS
import os


def generate_audio(
    text: str,
    output_path: str = "output/narration.mp3",
    language: str = "en",
    slow: bool = False
) -> str:
    """
    Convert text to speech using Google TTS.

    Args:
        text: The text to convert to speech
        output_path: Where to save the audio file
        language: Language code (en, es, fr, etc.)
        slow: Whether to speak slowly

    Returns:
        Path to the generated audio file
    """
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Generate speech
    tts = gTTS(text=text, lang=language, slow=slow)
    tts.save(output_path)

    print(f"Audio saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    # Test TTS
    test_text = "Am I the jerk for telling my roommate to stop eating my food? Here's what happened."
    generate_audio(test_text, "output/test_narration.mp3")
