"""Construit le reel vertical ANTARES (1080x1920) a partir de la voix off."""
import os, subprocess, imageio_ffmpeg, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
FPS = 30
D = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(D, 'assets')
FF = imageio_ffmpeg.get_ffmpeg_exe()

SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

INK = (7, 8, 10)
IVORY = (245, 241, 232)
GOLD = (201, 162, 39)
GOLD2 = (232, 200, 138)
RED = (193, 68, 14)
GREY = (138, 143, 152)


def bg():
    """fond : photo de ciel, tres assombrie + vignettage"""
    im = Image.open(os.path.join(ASSETS, 'hero.jpg')).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - W) // 2
    y = (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Brightness(im).enhance(0.32)
    im = ImageEnhance.Color(im).enhance(1.25)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    # vignettage
    v = Image.new('L', (W, H), 0)
    dv = ImageDraw.Draw(v)
    dv.ellipse((-W * 0.35, -H * 0.15, W * 1.35, H * 1.15), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(240))
    dark = Image.new('RGB', (W, H), (0, 0, 0))
    return Image.composite(im, dark, v)


def spaced(t, n=1):
    return (' ' * n).join(list(t))


def center(d, y, txt, font, fill, ls=0):
    if ls:
        txt = spaced(txt, ls)
    w = d.textlength(txt, font=font)
    d.text(((W - w) / 2, y), txt, font=font, fill=fill)
    return y


def frame(spec, i, total):
    im = bg()
    d = ImageDraw.Draw(im)
    # filet haut + marque
    d.line([(90, 150), (W - 90, 150)], fill=(*GOLD, 255), width=2)
    f = ImageFont.truetype(SANS_B, 30)
    d.text((90, 100), spaced('A N T A R E S', 0), font=f, fill=GOLD2)
    fnum = ImageFont.truetype(SANS, 24)
    d.text((W - 190, 104), 'ISSUE 01', font=fnum, fill=GREY)

    k = spec['kicker']
    d.text((90, 620), spaced(k.upper(), 1), font=ImageFont.truetype(SANS_B, 32), fill=GOLD)

    if spec.get('num'):
        fs = spec.get('numsize', 168)
        fn = ImageFont.truetype(SERIF_B, fs)
        col = spec.get('numcolor', RED)
        w = d.textlength(spec['num'], font=fn)
        d.text(((W - w) / 2, 700), spec['num'], font=fn, fill=col)
        y = 700 + fs * 1.25
    else:
        y = 720

    if spec.get('quote'):
        fq = ImageFont.truetype(SERIF, 66)
        words = spec['quote'].split()
        lines, cur = [], ''
        for wd in words:
            t = (cur + ' ' + wd).strip()
            if d.textlength(t, font=fq) > W - 200:
                lines.append(cur); cur = wd
            else:
                cur = t
        lines.append(cur)
        for ln in lines:
            wv = d.textlength(ln, font=fq)
            d.text(((W - wv) / 2, y), ln, font=fq, fill=IVORY)
            y += 84
        y += 10

    if spec.get('sub'):
        fsub = ImageFont.truetype(SANS, 44)
        words = spec['sub'].split()
        lines, cur = [], ''
        for wd in words:
            t = (cur + ' ' + wd).strip()
            if d.textlength(t, font=fsub) > W - 260:
                lines.append(cur); cur = wd
            else:
                cur = t
        lines.append(cur)
        for ln in lines:
            wv = d.textlength(ln, font=fsub)
            d.text(((W - wv) / 2, y), ln, font=fsub, fill=(215, 210, 198))
            y += 60

    if spec.get('cta'):
        d.line([(W / 2 - 60, y + 40), (W / 2 + 60, y + 40)], fill=GOLD, width=2)
        fc = ImageFont.truetype(SANS_B, 46)
        t = spaced('LINK IN BIO', 1)
        wv = d.textlength(t, font=fc)
        d.text(((W - wv) / 2, y + 90), t, font=fc, fill=GOLD)

    # pied
    d.line([(90, H - 150), (W - 90, H - 150)], fill=(*GOLD, 90), width=1)
    fp = ImageFont.truetype(MONO, 26)
    src = 'Source: AAVSO VSX via VizieR, 10,305,141 rows'
    d.text((90, H - 118), src, font=fp, fill=(110, 115, 124))
    cc = '%d / %d' % (i + 1, total)
    d.text((W - 150, H - 118), cc, font=fp, fill=(110, 115, 124))
    return im


SLIDES = [
    dict(kicker='Variable stars', num='10,305,141', numsize=150,
         sub='stars are catalogued as variable', dur=4.2),
    dict(kicker='The gap', num='5,470,795', numsize=150, numcolor=RED,
         sub='have no measured period', dur=5.4),
    dict(kicker='53.1 per cent', quote='Not a gap in coverage. Not a limit of the instruments. A gap in one number.',
         dur=7.4),
    dict(kicker='Still waiting', num='1,809,758', numsize=140, numcolor=RED,
         sub='rotating stars, still no period', dur=9.0),
    dict(kicker='Meanwhile', num='0.02%', numsize=190, numcolor=GOLD2,
         sub='of eclipsing binaries are missing a period', dur=4.2),
    dict(kicker='Why', quote='The easy ones were finished fifty years ago. The hard ones are still in the archive.',
         dur=5.6),
    dict(kicker='The Missing Periods', quote='Full story.', cta=True, dur=4.6),
]

# ---- images
tmp = os.path.join(D, '_frames')
os.makedirs(tmp, exist_ok=True)
paths = []
for i, s in enumerate(SLIDES):
    p = os.path.join(tmp, 's%02d.png' % i)
    frame(s, i, len(SLIDES)).save(p)
    paths.append(p)
    print('slide', i + 1, '->', p)

# ---- audio : duree reelle + 2,2 s de silence final
duree = 36.89 + 2.2
tot = sum(s['dur'] for s in SLIDES)
ratio = duree / tot
durs = [s['dur'] * ratio for s in SLIDES]
print('durees finales :', [round(x, 2) for x in durs], 'total %.2f' % sum(durs))

# ---- clips avec zoom lent
clips = []
for i, (p, dd) in enumerate(zip(paths, durs)):
    out = os.path.join(tmp, 'c%02d.mp4' % i)
    n = int(round(dd * FPS))
    cmd = [FF, '-y', '-loop', '1', '-i', p, '-t', '%.2f' % dd,
           '-vf', ("scale=1620:2880,zoompan=z='1.0+0.0009*in':x='iw/2-(iw/zoom/2)':"
                   "y='ih/2-(ih/zoom/2)':d=%d:s=1080x1920:fps=%d,fade=t=in:st=0:d=0.35,"
                   "fade=t=out:st=%.2f:d=0.35,format=yuv420p" % (n, FPS, max(0.01, dd - 0.35))),
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out]
    subprocess.run(cmd, check=True, capture_output=True)
    clips.append(out)
    print('clip', i + 1, 'ok')

# ---- concatenation
lst = os.path.join(tmp, 'list.txt')
with open(lst, 'w') as f:
    for c in clips:
        f.write("file '%s'\n" % c)

vo = os.path.join(ASSETS, 'reel_vo.mp3')
final = os.path.join(D, '../ANTARES_reel_01.mp4')
subprocess.run([FF, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', vo,
                '-af', 'apad=pad_dur=2.2,afade=t=out:st=35.4:d=1.5,loudnorm',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', final],
               check=True, capture_output=True)
print('OK ->', os.path.abspath(final))
