from natsumikan import (
    convert_to_youmu,
    convert_to_echo,
    convert_to_reverb
)
from pathlib import Path

wav_dir_path = Path("tests/wav/")
reimu_wav_path = wav_dir_path / "reimu.wav"
reimu_reverb_wav_path = wav_dir_path / "reimu_reverb.wav"
reimu_echo_wav_path = wav_dir_path / "reimu_echo.wav"

youmu_wav_path = wav_dir_path / "youmu.wav"
youmu_reverb_wav_path = wav_dir_path / "youmu_reverb.wav"
youmu_echo_wav_path = wav_dir_path / "youmu_echo.wav"

def test_reverb():
    convert_to_reverb(reimu_wav_path, reimu_reverb_wav_path)

def test_echo():
    convert_to_echo(reimu_wav_path, reimu_echo_wav_path)

def test_youmu():
    convert_to_youmu(reimu_wav_path, youmu_wav_path)

def test_youmu_echo():
    convert_to_echo(youmu_wav_path, youmu_echo_wav_path)

def test_youmu_reverb():
    convert_to_reverb(youmu_wav_path, youmu_reverb_wav_path)