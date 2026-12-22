"""Optional offline regeneration of the backing track from the checked-in video."""

import argparse
import hashlib
import subprocess as sp
from pathlib import Path

import numpy as np
import onnxruntime as rt
from scipy import ndimage, signal

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("model", type=Path, help="UVR-MDX-NET-Inst_HQ_3.onnx")
parser.add_argument("output", type=Path, help="A new M4A file for review")
args = parser.parse_args()
if args.output.exists() or args.output.suffix.lower() != ".m4a":
    parser.error("Choose a new M4A filename")
if (
    hashlib.sha256(args.model.read_bytes()).hexdigest()
    != "317554b07fe1ea5279a77f2b1520a41ea4b93432560c4ffd08792c30fddf9adc"
):
    parser.error("Unexpected separation model")
options = rt.SessionOptions()
options.intra_op_num_threads = 5
options.inter_op_num_threads = 1
model = rt.InferenceSession(
    str(args.model), sess_options=options, providers=["CPUExecutionProvider"]
)
name = model.get_inputs()[0].name
rate = 44100
n = 6144
hop = 1024
span = 255 * hop
edge = 12 * hop
blend = 36 * hop
step = span - 2 * edge - blend
media = Path(__file__).resolve().parent.parent / "media/06.mp4"
full = (
    np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-i",
                media,
                "-vn",
                "-ar",
                str(rate),
                "-ac",
                "2",
                "-f",
                "f32le",
                "-",
            ]
        ),
        dtype="float32",
    )
    .reshape(-1, 2)
    .T
)
size = full.shape[1]
mix = np.pad(full, ((0, 0), (edge, span)))
result = np.zeros_like(mix)
window = np.ones(span - 2 * edge, dtype=np.float32)
window[:blend] = np.linspace(0, 1, blend)
window[-blend:] = 1 - window[:blend]


def blend_original(mix, backing):
    """Crossfade to the original only between the vocal phrases of this recording."""
    # Seconds on the untrimmed 06.mp4 timeline. Leave the spoken introduction out.
    # Each tuple is fade-in start, fully original, fade-out start, fully separated.
    windows = [
        (33.80, 34.15, 55.49, 55.80),
        (131.96, 132.44, 153.99, 154.19),
        (230.61, 231.03, 252.38, 252.59),
        (338.93, 339.55, None, None),
    ]
    for start, inside, outside, end in windows:
        a, b = round(rate * start), round(rate * inside)
        c, d = (
            (size, size) if end is None else (round(rate * outside), round(rate * end))
        )
        # Complementary gains keep phase-aligned material at unity through the join.
        for left, right, rising in ((a, b, True), (c, d, False)):
            if left == right:
                continue
            w = np.linspace(0, np.pi, right - left, dtype=np.float32)
            w = 0.5 - 0.5 * np.cos(w)
            if not rising:
                w = w[::-1]
            backing[:, left:right] += w * (mix[:, left:right] - backing[:, left:right])
        backing[:, b:c] = mix[:, b:c]


def tame_peaks(data):
    """Use one envelope for both channels and reduce only short, loud peaks."""
    peaks = np.maximum(np.abs(data[0]), np.abs(data[1]))
    # Look 3 ms ahead and hold the reduction briefly after each peak.
    attack = round(rate * 0.003)
    release = round(rate * 0.018)
    hold = attack + release + 1
    peaks = ndimage.maximum_filter1d(peaks, size=hold, origin=hold // 2 - attack)
    gain = 0.91 / np.maximum(peaks, 0.91)
    for _ in range(2):
        gain = ndimage.uniform_filter1d(gain, size=attack)
    data *= gain


def encode(length, where):
    data = result[:, :length]
    blend_original(full, data)
    # Silence the spoken introduction without shifting any lyric cues.
    data[:, : round(33.75 * rate)] = 0
    tame_peaks(data)
    raw = data.T.astype("<f4").tobytes()
    sp.run(
        [
            "ffmpeg",
            "-n",
            "-loglevel",
            "error",
            "-f",
            "f32le",
            "-ar",
            str(rate),
            "-ac",
            "2",
            "-i",
            "-",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-movflags",
            "+faststart",
            where,
        ],
        input=raw,
        check=True,
    )


for i in range(0, size, step):
    x = mix[:, i : i + span]
    spec = signal.stft(x, nperseg=n, noverlap=n - hop, padded=False)[2][
        :, :-1, :
    ] * np.float32(n / 2)
    packed = np.stack((spec.real, spec.imag), axis=1).reshape(1, 4, n // 2, 256)
    packed[:, :, :3] = 0
    y = model.run(None, {name: packed})[0][0]
    z = (y[::2] + 1j * y[1::2]) * 1.02
    z[:, :4] = spec[:, :4]
    # Attenuate faint residues where the removed voice dominates the mix.
    vocal = np.abs(spec - z)
    music = np.abs(z)
    dominance = ndimage.uniform_filter(vocal / (music + vocal + 1e-6), size=(1, 5, 3))
    z *= 1 - 0.85 * np.clip((dominance - 0.50) * 2.1, 0, 1)
    wav = signal.istft(
        np.pad(z, ((0, 0), (0, 1), (0, 0))) / (n / 2), nperseg=n, noverlap=n - hop
    )[1]
    w = window.copy()
    if i == 0:
        w[:blend] = 1
    result[:, i : i + len(w)] += wav[:, edge:-edge] * w
    if i // step % 10 == 0:
        print(round(i / rate), flush=True)
encode(size, str(args.output))
