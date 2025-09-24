from pydub import AudioSegment

# m4a -> wav 변환
input_file = "sample.m4a"
output_file = "sample.wav"

# 파일 불러오기
audio = AudioSegment.from_file(input_file, format="m4a")

# wav (16kHz, mono)로 변환
audio = audio.set_frame_rate(16000).set_channels(1)
audio.export(output_file, format="wav")

print(f"✅ 변환 완료: {output_file}")
