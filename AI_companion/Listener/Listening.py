import os
import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel


class Listener:
    def __init__(
        self,
        model_size="base",
        language="en",
        device="cpu",
        compute_type="int8",
        sample_rate=16000,
        duration=3,
        beam_size =1,
        vad_filter=True
    ):
        self.sample_rate = sample_rate
        self.duration = duration
        self.audio_file = "temp.wav"

        print("Loading Whisper model...")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

        self.language = language

        print("✅ Listener Ready!")

    def record(self):
        print("🎤 Listening...")
        print(sd.query_devices(1))

        recording = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
            device = 2
        )

        sd.wait()

        write(self.audio_file, self.sample_rate, recording)

        print("✅ Recording Complete")

    def transcribe(self):
        segments, _ = self.model.transcribe(
            self.audio_file,
            language=self.language
        )

        text = ""

        for segment in segments:
            text += segment.text

        return text.strip()

    def listen(self):
        self.record()

        text = self.transcribe()

        if os.path.exists(self.audio_file):
            os.remove(self.audio_file)
        print(text)

        return text
    

