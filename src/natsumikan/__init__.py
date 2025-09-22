from pydub import AudioSegment
import librosa
import soundfile as sf
from pathlib import Path
import numpy as np

def convert_to_echo(
    input_wav_path: Path | str,
    output_wav_path: Path | str,
    delay:int = 500,
    num_echos:int = 3,
    decay:int = 500
    ):
    audio = AudioSegment.from_wav(input_wav_path)
    echo_audio = add_echo(audio, delay=delay, num_echos=num_echos, decay=decay)
    echo_audio.export(output_wav_path, format="wav")

def convert_to_youmu(
    input_wav_path: Path | str,
    output_wav_path: Path | str):

    raw_wave, samplerate = sf.read(input_wav_path)
    raw_wave = librosa.effects.pitch_shift(raw_wave, sr=samplerate, n_steps=3.6)#12 = 200%, 130% pitch
    sf.write(file=output_wav_path, data=raw_wave, samplerate=samplerate)

def convert_to_reverb(
    input_wav_path: Path | str,
    output_wav_path: Path | str,
    reverberance:int =60,
    damping:int =40,
    room_scale:int =80):

    raw_wave, samplerate = sf.read(input_wav_path)
    raw_wave = add_reverb(raw_wave, reverberance=reverberance, damping=damping, room_scale=room_scale)
    sf.write(file=output_wav_path, data=raw_wave, samplerate=samplerate)


def wav_pitch_change(
    input_wav_path: Path | str,
    output_wav_path: Path | str,
    n_steps: int
    ):

    raw_wave, samplerate = sf.read(input_wav_path)
    librosa.effects.pitch_shift(raw_wave, sr=samplerate, n_steps=n_steps)
    sf.write(file=output_wav_path, data=raw_wave, samplerate=samplerate)

#----------------------------------------------------------------------------------------------
# 以下のコードはこちらからお借りした。
# #https://qiita.com/Tadataka_Takahashi/items/1c1681bc2e931b92bca9
#--------------------------------------------------------------------------------------------------------
def add_echo(sound: AudioSegment, delay:int, num_echos:int, decay:int):
    echo = sound.fade_out(duration=decay)
    for i in range(num_echos):
        echo_delay = delay * (i + 1)
        echo_decay = decay * (num_echos - i)
        delayed_echo = AudioSegment.silent(duration=echo_delay) + echo.fade_out(duration=echo_decay)
        sound = sound.overlay(delayed_echo)
    return sound

def add_reverb(samples, reverberance:int =50, damping=50, room_scale=75):

    # パラメータを正規化
    reverberance = max(0, min(100, reverberance)) / 100
    damping = max(0, min(100, damping)) / 100
    room_scale = max(0, min(100, room_scale)) / 100

    delay_samples = int(8000 * room_scale * 0.1)
    decay = 1 - damping
    # リバーブを適用
    reverb_samples = np.zeros_like(samples)
    for i in range(len(samples)):
        if i < delay_samples:
            reverb_samples[i] = samples[i]
        else:
            reverb_samples[i] = samples[i] + reverberance * decay * reverb_samples[i - delay_samples]
    
    return reverb_samples