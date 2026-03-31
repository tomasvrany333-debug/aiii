"""
Reddit Story Shorts Agent
Main script that orchestrates the entire pipeline.
"""
import os
import argparse
from datetime import datetime
from dotenv import load_dotenv

from story_generator import generate_story
from tts_generator import generate_audio
from video_generator import generate_video

load_dotenv()


def create_short(
    story_type: str = "AITA",
    tone: str = "dramatic",
    length: str = "short",
    background_video: str = "assets/background.mp4",
    output_dir: str = "output"
) -> dict:
    """
    Create a complete Reddit story short.

    Args:
        story_type: Type of Reddit story (AITA, TIFU, nosleep, etc.)
        tone: Tone of the story (dramatic, funny, wholesome, scary)
        length: Story length (short, medium, long)
        background_video: Path to background video file
        output_dir: Directory for output files

    Returns:
        dict with paths to generated files
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    print("=" * 50)
    print("REDDIT STORY SHORTS AGENT")
    print("=" * 50)

    # Step 1: Generate Story
    print("\n[1/3] Generating story with Claude...")
    story_data = generate_story(
        story_type=story_type,
        tone=tone,
        length=length
    )
    print(f"Title: {story_data['title']}")
    print(f"Story: {story_data['story'][:100]}...")

    # Save story to file
    story_path = os.path.join(output_dir, f"story_{timestamp}.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(story_path, 'w') as f:
        f.write(f"Title: {story_data['title']}\n\n")
        f.write(story_data['story'])

    # Step 2: Generate Audio
    print("\n[2/3] Generating audio narration...")
    audio_path = os.path.join(output_dir, f"narration_{timestamp}.mp3")

    # Combine title and story for narration
    full_narration = f"{story_data['title']}. {story_data['story']}"
    generate_audio(full_narration, audio_path)

    # Step 3: Generate Video
    print("\n[3/3] Generating video...")
    video_path = os.path.join(output_dir, f"short_{timestamp}.mp4")

    if not os.path.exists(background_video):
        print(f"\nWARNING: Background video not found at '{background_video}'")
        print("Please add a background video to the 'assets' folder.")
        print("Skipping video generation.\n")
        return {
            "story": story_path,
            "audio": audio_path,
            "video": None,
            "story_data": story_data
        }

    generate_video(
        audio_path=audio_path,
        background_video_path=background_video,
        story_text=full_narration,
        output_path=video_path
    )

    print("\n" + "=" * 50)
    print("COMPLETE!")
    print("=" * 50)
    print(f"Story: {story_path}")
    print(f"Audio: {audio_path}")
    print(f"Video: {video_path}")

    return {
        "story": story_path,
        "audio": audio_path,
        "video": video_path,
        "story_data": story_data
    }


def main():
    parser = argparse.ArgumentParser(description="Generate Reddit Story Shorts")
    parser.add_argument(
        "--type", "-t",
        default="AITA",
        choices=["AITA", "TIFU", "relationship_advice", "nosleep", "petty_revenge", "malicious_compliance"],
        help="Type of Reddit story"
    )
    parser.add_argument(
        "--tone",
        default="dramatic",
        choices=["dramatic", "funny", "wholesome", "scary"],
        help="Tone of the story"
    )
    parser.add_argument(
        "--length", "-l",
        default="short",
        choices=["short", "medium", "long"],
        help="Story length (short=30s, medium=45s, long=60s)"
    )
    parser.add_argument(
        "--background", "-b",
        default="assets/background.mp4",
        help="Path to background video"
    )
    parser.add_argument(
        "--output", "-o",
        default="output",
        help="Output directory"
    )

    args = parser.parse_args()

    create_short(
        story_type=args.type,
        tone=args.tone,
        length=args.length,
        background_video=args.background,
        output_dir=args.output
    )


if __name__ == "__main__":
    main()
