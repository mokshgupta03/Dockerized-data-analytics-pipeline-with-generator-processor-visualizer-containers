from PIL import Image
import os
import time

OUT_DIR = '/data/output'

def build_report(out_dir):
    hist = os.path.join(out_dir, 'hist.png')
    box = os.path.join(out_dir, 'boxplot.png')
    report = os.path.join(out_dir, 'report.png')

    if not (os.path.exists(hist) and os.path.exists(box)):
        return False

    im1 = Image.open(hist).convert('RGBA')
    im2 = Image.open(box).convert('RGBA')

    w = max(im1.width, im2.width)
    def pad(im, width):
        if im.width == width:
            return im
        new = Image.new('RGBA', (width, im.height), (255,255,255,255))
        new.paste(im, (0,0))
        return new
    im1 = pad(im1, w)
    im2 = pad(im2, w)

    total_h = im1.height + im2.height
    new_img = Image.new('RGBA', (w, total_h), (255,255,255,255))
    new_img.paste(im1, (0,0))
    new_img.paste(im2, (0, im1.height))

    new_img.convert('RGB').save(report)
    print(f"[visualizer] Report created: {report}")
    return True

if __name__ == '__main__':
    print('[visualizer] Waiting for charts to appear...')
    while True:
        try:
            ok = build_report(OUT_DIR)
            if ok:
                time.sleep(30)
            else:
                time.sleep(5)
        except Exception as e:
            print('[visualizer] Error:', e)
            time.sleep(5)
