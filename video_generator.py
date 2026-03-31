"""
Video Generator - Combines background video, audio, and subtitles
"""
from moviepy.editor import (
    VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip,
    concatenate_videoclips
)
import os
import textwrap


def create_subtitle_clips(text: str, audio_duration: float, video_size: tuple) -> list:
    """
    Create subtitle clips that appear word by word or in chunks.

    Args:
        text: The full story text
        audio_duration: Duration of the audio in seconds
        video_size: (width, height) of the video

    Returns:
        List of TextClip objects
    """
    words = text.split()
    words_per_chunk = 4  # Show 4 words at a time
    chunks = []

    for i in range(0, len(words), words_per_chunk):
        chunk = ' '.join(words[i:i + words_per_chunk])
        chunks.append(chunk)

    duration_per_chunk = audio_duration / len(chunks)
    subtitle_clips = []

    for i, chunk in enumerate(chunks):
        txt_clip = TextClip(
            chunk,
            fontsize=50,
            color='white',
            font='Arial-Bold',
            stroke_color='black',
            stroke_width=2,
            size=(video_size[0] - 80, None),
            method='caption'
        )
        txt_clip = txt_clip.set_position('center')
        txt_clip = txt_clip.set_start(i * duration_per_chunk)
        txt_clip = txt_clip.set_duration(duration_per_chunk)
        subtitle_clips.append(txt_clip)

    return subtitle_clips


def generate_video(
    audio_path: str,
    background_video_path: str,
    story_text: str,
    output_path: str = "output/final_short.mp4",
    target_resolution: tuple = (1080, 1920)  # 9:16 for Shorts
) -> str:
    """
    Generate the final video with background, audio, and subtitles.

    Args:
        audio_path: Path to the narration audio
        background_video_path: Path to background video (Minecraft parkour, etc.)
        story_text: The story text for subtitles
        output_path: Where to save the final video
        target_resolution: Video resolution (width, height)

    Returns:
        Path to the generated video
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Load audio to get duration
    audio = AudioFileClip(audio_path)
    duration = audio.duration

    # Load and prepare background video
    bg_video = VideoFileClip(background_video_path)

    # Loop video if it's shorter than audio
    if bg_video.duration < duration:
        loops_needed = int(duration / bg_video.duration) + 1
        bg_video = concatenate_videoclips([bg_video] * loops_needed)

    # Trim to match audio duration
    bg_video = bg_video.subclip(0, duration)

    # Resize to target resolution (9:16 vertical)
    # Center crop if needed
    bg_video = bg_video.resize(height=target_resolution[1])
    if bg_video.w > target_resolution[0]:
        x_center = bg_video.w / 2
        x1 = x_center - target_resolution[0] / 2
        bg_video = bg_video.crop(x1=x1, width=target_resolution[0])

    # Create subtitle clips
    subtitle_clips = create_subtitle_clips(story_text, duration, target_resolution)

    # Compose final video
    final_video = CompositeVideoClip(
        [bg_video] + subtitle_clips,
        size=target_resolution
    )

    # Add audio
    final_video = final_video.set_audio(audio)

    # Export
    final_video.write_videofile(
        output_path,
        fps=30,
        codec='libx264',
        audio_codec='aac',
        threads=4
    )

    # Cleanup
    audio.close()
    bg_video.close()
    final_video.close()

    print(f"Video saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    # Test with placeholder paths
    print("Video generator module loaded.")
    print("Use generate_video() with your audio and background video paths.")
