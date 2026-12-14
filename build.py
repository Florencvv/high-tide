"""Entry point for HIGH TIDE. All output stays under ./out."""
import argparse
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
def run(script,*args):
    subprocess.run([sys.executable,'-B',str(ROOT/'src'/script),*map(str,args)],cwd=ROOT,check=True)
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Build the 99 second animated short HIGH TIDE / Cinema Final')
    p.add_argument('stage',choices=['stills','render','music','check','finish','all','preview'])
    p.add_argument('--width',type=int,choices=[1920,2560,3840],default=3840)
    p.add_argument('--samples',type=int,choices=[1,2,4],default=2)
    p.add_argument('--at',nargs='+',type=float,default=[2.12,9.5,11.6,18.3,29.5,31,34.6,40.8,43,48.5,53,62.5,69.7,86.1,92.25,98.2])
    p.add_argument('--takes',nargs='+',type=int,choices=range(33))
    p.add_argument('--redo',action='store_true',help='Rebuild selected takes even if they already exist')
    args=p.parse_args()
    (ROOT/'out').mkdir(exist_ok=True)
    job=args.stage
    settings=(args.width,args.samples)
    if args.takes is not None and job not in ('render','check','preview'):
        p.error('--takes is for render, check or preview')
    if job=='preview':
        if args.takes is not None and len(args.takes)!=1:
            p.error('Choose one take for preview')
        number=(args.takes or [0])[0]
        run('film.py',*settings,number,*(['--redo'] if args.redo else []))
        run('check.py',*settings,number)
        print(ROOT/'out'/f'master-{args.width}-{args.samples}'/f'view-{number:02d}.mp4')
    if job=='stills':run('render.py',args.width,*args.at)
    if job in ('render','all'):run('film.py',*settings,*(args.takes or []),*(['--redo'] if args.redo else []))
    if job in ('music','all'):run('score.py')
    if job in ('check','all'):run('check.py',*settings,*(args.takes or []))
    if job in ('finish','all'):run('finish.py',*settings)
