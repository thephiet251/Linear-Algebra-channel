"""Giọng đọc tiếng Việt chạy ngay trên máy (Piper + giọng VAIS1000)."""
import hashlib
import os
import wave
from pathlib import Path

from piper_tts import PiperVoice, SynthesisConfig

GOC = Path(__file__).resolve().parent.parent
MODEL = Path(os.environ.get("GIONG_DOC", GOC / "assets/vits-piper-vi_VN-vais1000-medium"))
CACHE = GOC / "media/giong_doc"
_giong = None


def doc(loi: str, cham: float = 1.3, nghi_cau: float = 0.35) -> tuple[str, float]:
    """Trả về (đường dẫn file wav, số giây). Câu đã đọc rồi thì lấy lại từ cache."""
    global _giong
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.sha1(f"{cham}|{nghi_cau}|{loi}".encode()).hexdigest()[:16] + ".wav")
    if not f.exists():
        _giong = _giong or PiperVoice.load(str(MODEL / "vi_VN-vais1000-medium.onnx"))
        tam = f.with_suffix(".tam")
        with wave.open(str(tam), "wb") as w:
            for i, cau in enumerate(_giong.synthesize(loi, SynthesisConfig(length_scale=cham))):
                if i == 0:
                    w.setnchannels(cau.sample_channels)
                    w.setsampwidth(cau.sample_width)
                    w.setframerate(cau.sample_rate)
                else:  # nghỉ giữa hai câu
                    w.writeframes(bytes(int(nghi_cau * cau.sample_rate) * cau.sample_width))
                w.writeframes(cau.audio_int16_bytes)
        tam.rename(f)
    with wave.open(str(f)) as w:
        return str(f), w.getnframes() / w.getframerate()
