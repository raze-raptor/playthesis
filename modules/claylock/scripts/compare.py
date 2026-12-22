"""Compare two aligned silhouette masks. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageChops

def mask(path, alpha, threshold):
    with Image.open(path) as im:
        if alpha and 'A' not in im.getbands():
            raise ValueError('Expected an alpha channel')
        channel = im.getchannel('A') if alpha else im.convert('L')
        result = channel.point(lambda v: 255 if v >= threshold else 0)
        if not result.getbbox() or result.getextrema()[0] == 255:
            raise ValueError('Mask needs both foreground and background')
        return result

def compare(a, b, out):
    if a.size != b.size:
        raise ValueError('Use equal canvas dimensions. No automatic stretching.')
    shared = ImageChops.darker(a, b)
    missing = ImageChops.subtract(a, b)
    extra = ImageChops.subtract(b, a)
    result = Image.new('RGB', a.size, '#101829')
    for layer, colour in [(shared, '#e5ebf2'), (missing, '#ff715e'), (extra, '#28d9e7')]:
        result.paste(colour, (0, 0, *a.size), layer)
    hit, lost, added = [layer.histogram()[255] for layer in (shared, missing, extra)]
    with out.open('xb') as stream:
        result.save(stream, 'PNG')
    print(f'IoU {hit/(hit+lost+added):.4f} | missing {lost} px | extra {added} px')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference')
    p.add_argument('model')
    p.add_argument('output', type=Path)
    p.add_argument('--alpha', action='store_true')
    p.add_argument('--threshold', type=int, default=128)
    args = p.parse_args()
    if not 1 <= args.threshold <= 255:
        p.error('Threshold must be 1 to 255')
    try:
        compare(mask(args.reference, args.alpha, args.threshold),
                mask(args.model, args.alpha, args.threshold), args.output)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
