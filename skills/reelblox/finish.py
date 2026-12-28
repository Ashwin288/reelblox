"""Combine a portrait edit, finished soundtrack and aligned captions."""
import argparse, json, subprocess, tempfile
from pathlib import Path

def stamp(t):
    n=round(t*100)
    return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'

def captions(words,c,duration):
    rgb=bytes.fromhex(c['active'][1:])
    color=rgb[::-1].hex()
    lines=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920',
           '[V4+ Styles]',
           'Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
           f"Style: Default,{c['font']},{c['size']},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,{c['outline']},0,2,75,75,{c['bottom']},1",
           '[Events]','Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
    last=0
    groups=[]
    if not words:
        raise SystemExit('Empty word list')
    for w in words:
        a,b=w['start'],w['end']
        token=w['word'].strip()
        if not (last<=a<b<=duration and token and token.isprintable()) or any(x in token for x in '{}\\'):
            raise SystemExit(f'Invalid text or overlapping/out-of-range times at {token}')
        if not groups or len(groups[-1])>=c['words_per_group'] or groups[-1][-1].get('break') or a-last>.4:
            groups.append([])
        groups[-1].append(w)
        last=b
    for group in groups:
        for active in group:
            phrase=' '.join(('{\\c&H'+color+'&}'+w['word'].upper()+'{\\r}') if w is active else w['word'].upper() for w in group)
            lines.append(f"Dialogue: 0,{stamp(active['start'])},{stamp(active['end'])},Default,,0,0,0,,{phrase}")
    return '\n'.join(lines)+'\n'

def probe(path,stream):
    data=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_streams','-of','json',path]))
    if not data['streams']:
        raise SystemExit(f'Missing {stream} stream in {path}')
    return data['streams'][0]

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('picture',type=Path)
p.add_argument('mix',type=Path)
p.add_argument('words',type=Path,nargs='?')
p.add_argument('output',type=Path)
p.add_argument('--no-captions',action='store_true')
a=p.parse_args()
cfg=json.loads(Path(__file__).with_name('preset.json').read_text())
d=cfg['seconds']
if a.output.exists() or a.output.suffix.lower()!='.mp4':
    p.error('Choose a new .mp4 filename')
if bool(a.words)==a.no_captions:
    p.error('Supply either a words file or --no-captions')
for file,stream in [(a.picture,'v:0'),(a.mix,'a:0')]:
    info=probe(file.resolve(),stream)
    if abs(float(info.get('duration',0))-d)>.05:
        p.error(f'Edit {file} to {d} seconds before export')
with tempfile.TemporaryDirectory() as tmp:
    vf='fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1'
    if a.words:
        words=json.loads(a.words.read_text(encoding='utf-8-sig'))
        Path(tmp,'words.ass').write_text(captions(words,cfg['captions'],d),encoding='utf-8')
        vf+=',ass=words.ass'
    subprocess.run(['ffmpeg','-v','error','-n','-i',a.picture.resolve(),'-i',a.mix.resolve(),
        '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-vf',vf,'-t',str(d),
        '-c:v','libx264','-preset','veryfast','-threads','4','-crf','17','-pix_fmt','yuv420p',
        '-c:a','aac','-b:a','192k','-movflags','+faststart',a.output.resolve()],cwd=tmp,check=True)
v=probe(a.output.resolve(),'v:0')
if int(v['nb_frames'])!=d*30 or abs(float(probe(a.output.resolve(),'a:0')['duration'])-d)>.05:
    raise SystemExit('Output failed duration check. Inspect the source timing.')
print(a.output,v['width'],v['height'],v['nb_frames'],'frames')
