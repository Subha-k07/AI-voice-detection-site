from pydub import AudioSegment
a = AudioSegment.from_mp3("sample.mp3")
print(len(a))
