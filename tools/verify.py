"""Decode a finished HIGH TIDE master. Optionally compare its picture to a previous mix."""
import argparse
import hashlib
from fractions import Fraction
from pathlib import Path

import av
import numpy as np


def picture(path):
    with av.open(str(path)) as movie:
        track = movie.streams.video[0]
        digest = hashlib.sha256(track.codec_context.extradata or b'')
        count = 0
        for packet in movie.demux(track):
            if packet.dts is None:
                continue
            if packet.pts * packet.time_base != Fraction(count, 60):
                raise ValueError(f'Unexpected timestamp at frame {count}')
            digest.update(packet.size.to_bytes(4, 'big'))
            digest.update(packet)
            count += 1
        if count != 5940:
            raise ValueError(f'Expected 5940 packets, got {count}')
        return digest.digest()


def verify(path):
    with av.open(str(path)) as movie:
        track = movie.streams.video[0]
        track.thread_type = 'AUTO'
        if track.average_rate != 60 or track.duration * track.time_base != 99:
            raise ValueError('Expected 99 seconds at 60 fps')
        count = 0
        for frame in movie.decode(track):
            if frame.pts * frame.time_base != Fraction(count, 60):
                raise ValueError(f'Unexpected frame time at {count}')
            count += 1
        if count != 5940:
            raise ValueError(f'Expected 5940 frames, got {count}')
        print(f'{track.width} x {track.height} / {count} frames')
    with av.open(str(path)) as movie:
        track = movie.streams.audio[0]
        if (track.rate, track.layout.name) != (48000, 'stereo'):
            raise ValueError('Expected 48 kHz stereo')
        if abs(track.duration * track.time_base - 99) > .022:
            raise ValueError('Unexpected track length')
        samples, peak = 0, 0.
        for frame in movie.decode(track):
            samples += frame.samples
            peak = max(peak, float(np.max(np.abs(frame.to_ndarray()))))
        if not 48000 * 99 <= samples < 48000 * 99 + 1024:
            raise ValueError('Unexpected sample count')
        print(f'{samples} stereo samples including AAC padding / peak {peak:.4f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie', type=Path)
    parser.add_argument('--compare', type=Path, help='Previous master at the same resolution')
    args = parser.parse_args()
    verify(args.movie)
    if args.compare:
        if picture(args.movie) != picture(args.compare):
            raise ValueError('Encoded picture differs')
        print('Video packets match')
