import yt_dlp
from pydub import AudioSegment
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

# Anchor DOWNLOAD_DIR to the project's D: drive location, not wherever the script happens to run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, '..', 'downloads')
DOWNLOAD_DIR = os.path.abspath(DOWNLOAD_DIR)
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url: str) -> str:
    output_path = os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s')
    ydl_opts = {
    "format": "bestaudio",
    "outtmpl": output_path,
    "noplaylist": True,
    "quiet": False,
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "wav",
        "preferredquality": "192",
    }],
}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # Get the REAL final path yt-dlp saved, after postprocessing —
        # more reliable than guessing with .replace()
        final_path = info['requested_downloads'][0]['filepath']
        return final_path


def convert_audio_to_wav(input_path: str) -> str:
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000)
    audio.export(output_path, format="wav")
    return output_path


def chunk_audio(wav_path: str, chunk_minutes: int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000
    chunks = []

    for i, start in enumerate(range(0, len(audio), chunk_ms)):
        chunk = audio[start:start + chunk_ms]
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path, format="wav")
        chunks.append(chunk_path)
    return chunks


def process_input(source: str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("Detected YouTube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local audio file. Converting to WAV...")
        wav_path = convert_audio_to_wav(source)

    print("Chunking audio...")
    chunks = chunk_audio(wav_path)
    print(f"Audio processing complete. {len(chunks)} chunks created.")
    return chunks

# if __name__ == "__main__":
#     chunks = process_input("https://www.youtube.com/watch?v=rJ1Qao09CFI")
#     print(chunks)