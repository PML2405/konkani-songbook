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


def encode(length, where):
    data = result[:, :length]
    level = np.max(np.abs(data))
    raw = (data.T * (0.91 / max(0.6, level))).astype("<f4").tobytes()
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
            "192k",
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
