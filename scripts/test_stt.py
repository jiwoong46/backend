import os
from pathlib import Path
from pydub import AudioSegment
from app.services.speech_service import clova_stt

# 변환 대상 파일 자동 탐색
def find_audio_file() -> str:
    # 현재 scripts 상위 (backend/) 폴더 기준 탐색
    base_dir = Path(__file__).resolve().parent.parent
    candidates = list(base_dir.glob("*.m4a")) + list(base_dir.glob("*.wav"))

    # 파일 이름에 '녹음' 또는 'record'가 포함된 경우 우선 선택
    for f in candidates:
        if "녹음" in f.stem or "record" in f.stem.lower():
            return str(f)

    # 기본 sample.wav 사용
    return str(base_dir / "sample.wav")


if __name__ == "__main__":
    input_file = find_audio_file()
    print(f"🎧 입력 파일: {input_file}")

    # 확장자가 m4a면 wav로 변환
    if input_file.endswith(".m4a"):
        output_file = str(Path(input_file).with_suffix(".wav"))
        audio = AudioSegment.from_file(input_file, format="m4a")
        audio.export(output_file, format="wav")
        print(f"✅ 변환 완료: {output_file}")
        input_file = output_file

    try:
        text = clova_stt(input_file)
        print("🎤 인식된 텍스트:", text.get("text", "인식 실패"))
    except Exception as e:
        print("❌ 오류 발생:", e)
