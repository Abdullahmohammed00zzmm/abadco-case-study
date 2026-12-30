import subprocess as sp
from pathlib import Path
base=Path('abadco/assets')
args=['ffmpeg','-loglevel','error','-y','-i',str(base/'audio/voiceover-original.mp3'),'-i',str(base/'audio/music-bed.mp3')]
fx=[('whoosh',110,.22),('map-pop',245,.16),*[('click',i-9,.24) for i in [1331,1407,1490]],('paper',1779,.32),('whoosh',1928,.18),('fuel-warning',3521,.12),('chime',5040,.24)]
filters=['[0:a]aresample=48000,volume=0.57,asplit[v][w]','[v]atrim=end_sample=6548800[a]','[w]atrim=start_sample=6548800,asetpts=PTS-STARTPTS,adelay=6932800S:all=1[b]',"""[1:a]volume='0.15+0.55*max(0,min(1,min((t-136.43)/0.8,(144.43-t)/0.8)))+0.24*clip((t-168.3)/0.8,0,1)':eval=frame,afade=t=out:st=170:d=3.3[m]"""]
tracks='[a][b][m]'
for i,(name,frame,gain) in enumerate(fx):
 args+=['-i',str(base/('sfx/'+name+'.wav'))]
 filters.append(f'[{i+2}:a]aresample=48000,volume={gain},adelay={frame*1600}S:all=1[s{i}]')
 tracks+=f'[s{i}]'
filters.append(tracks+f'amix=inputs={len(fx)+3}:normalize=0,alimiter=limit=0.82:level=false:latency=true[out]')
sp.run(args+['-filter_complex',';'.join(filters),'-map','[out]','-ar','48000','-ac','2',str(base/'mix.wav')],check=True)
