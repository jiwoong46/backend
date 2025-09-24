import wave
import struct

# 1초짜리 무음 wav 파일 생성
def make_silent_wav(filename="sample.wav", duration=1, framerate=16000):
    n_frames = duration * framerate
    with wave.open(filename, "w") as wf:
        wf.setnchannels(1)        # 모노
        wf.setsampwidth(2)        # 16비트
        wf.setframerate(framerate)
        for _ in range(n_frames):
            wf.writeframes(struct.pack('<h', 0))  # 무음 (샘플값 0)

if __name__ == "__main__":
    make_silent_wav()
    print("✅ sample.wav 파일 생성 완료")
