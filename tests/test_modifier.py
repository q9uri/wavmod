from natsumikan import (
    convert_to_youmu,
    convert_to_echo,
    convert_to_reverb,
    cahnge_speed,
    voicecanger_robot,
    voicecanger_down,
    voicecanger_up,
    add_white_noise
)
from pathlib import Path

wav_dir_path = Path("tests/wav/")
reimu_wav_path = wav_dir_path / "reimu.wav"
reimu_reverb_wav_path = wav_dir_path / "reimu_reverb.wav"
reimu_echo_wav_path = wav_dir_path / "reimu_echo.wav"
reimu_white_noise_path = wav_dir_path / "reimu_white_noise.wav"

reimu_slow_path = wav_dir_path / "reimu_slow.wav"

reimu_vc_robot_path = wav_dir_path / "reimu_vc_robot.wav"
reimu_vc_down_path = wav_dir_path / "reimu_vc_down.wav"
reimu_vc_up_path = wav_dir_path / "reimu_vc_up.wav"

youmu_wav_path = wav_dir_path / "youmu.wav"
youmu_reverb_wav_path = wav_dir_path / "youmu_reverb.wav"
youmu_echo_wav_path = wav_dir_path / "youmu_echo.wav"

def test_cahnge_speed():
    cahnge_speed(reimu_wav_path, reimu_slow_path, speed=0.5)

def test_voicecanger_robot():
    voicecanger_robot(reimu_wav_path, reimu_vc_robot_path)

def test_voicecanger_down():
    voicecanger_down(reimu_wav_path, reimu_vc_down_path)

def test_voicecanger_up():
    voicecanger_up(reimu_wav_path, reimu_vc_up_path)

def test_white_noise():
    add_white_noise(reimu_wav_path, reimu_white_noise_path)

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