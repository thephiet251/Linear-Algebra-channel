"""Giọng đọc tiếng Anh chạy ngay trên máy (mô hình Kokoro, giọng nam am_michael)."""
import hashlib
import os
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro

GOC = Path(__file__).resolve().parent.parent
MODEL = Path(os.environ.get("GIONG_DOC", GOC / "assets/kokoro"))
CACHE = GOC / "media/giong_doc"
GIONG = "am_michael"
_may = None


def doc(loi: str, toc_do: float = 0.95) -> tuple[str, float]:
    """Trả về (đường dẫn file wav, số giây). Câu đã đọc rồi thì lấy lại từ cache."""
    global _may
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.sha1(f"{GIONG}|{toc_do}|{loi}".encode()).hexdigest()[:16] + ".wav")
    if not f.exists():
        _may = _may or Kokoro(str(MODEL / "kokoro-v1.0.onnx"), str(MODEL / "voices-v1.0.bin"))
        am, tan_so = _may.create(loi, voice=GIONG, speed=toc_do, lang="en-us")
        sf.write(f, am, tan_so)
    return str(f), sf.info(str(f)).duration
