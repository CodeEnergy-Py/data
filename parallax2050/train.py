import argparse,hashlib,json,math,time
from pathlib import Path
import torch
import torch.nn.functional as F
from model import Parallax,objective
P=Path(__file__).parent
def data(root):
    rng=torch.Generator().manual_seed(1723);seen=set();parts=[];meta={}
    for i in range(1,13):
        rows=[];docs=0
        with open(root/f'shard_{i}.jsonl.bin','rb') as f:
            for line in f:
                try:b=json.loads(line)['content'].encode('utf-8')
                except (ValueError,KeyError,AttributeError):continue
                if len(b)<1032:continue
                key=hashlib.sha256(b).digest()
                if key in seen:continue
                seen.add(key);docs+=1
                if i<12:
                    for j in torch.randperm(len(b)//264,generator=rng)[:3].tolist():rows.append(b[j*264:j*264+264])
                else:
                    j=int(torch.randint(len(b)-1032+1,(1,),generator=rng));rows.append(b[j:j+1032])
                if docs==(600 if i<12 else 256):break
        a=torch.frombuffer(bytearray(b''.join(rows)),dtype=torch.uint8).reshape(-1,264 if i<12 else 1032).clone();parts.append(a);meta[str(i)]={'documents':docs,'windows':len(a)}
    torch.save((torch.cat(parts[:-1]),parts[-1]),P/'samples.pt');(P/'data.json').write_text(json.dumps(meta,indent=2));print(meta,flush=True)
@torch.no_grad()
def assess(m,va,mode,length=256,start=0,count=64):
    m.eval();loss=0.;weights=torch.zeros(4);n=0
    for x in va[start:start+count,:length+1].split(8):
        x=x.long();z,heads,w=m(x[:,:-1],mode,True);loss+=F.cross_entropy(z.flatten(0,1),x[:,1:].flatten(),reduction='sum').item();n+=x.shape[0]*length
        if w is not None:weights+=w.sum((0,1)).cpu()
    return {'ppl':math.exp(loss/n),'targets':n,'weights':(weights/n).tolist()}
def main():
    a=argparse.ArgumentParser();a.add_argument('--mode',choices=['plain','aux','revision'],default='revision');a.add_argument('--seed',type=int,default=42);a.add_argument('--steps',type=int,default=128);a.add_argument('--root',type=Path,default=Path('/mnt/data/fineweb'));a.add_argument('--prepare',action='store_true');a= a.parse_args();torch.set_num_threads(4)
    if a.prepare:data(a.root);return
    torch.manual_seed(a.seed);tr,va=torch.load(P/'samples.pt',weights_only=True);m=Parallax();opt=torch.optim.AdamW(m.parameters(),lr=.0008,weight_decay=.01,fused=True);g=torch.Generator().manual_seed(a.seed+1)
    path=P/f'{a.mode}{a.seed}';r={'mode':a.mode,'seed':a.seed,'parameters':sum(p.numel() for p in m.parameters()),'batch':8,'context':64,'history':[{'step':0, 'eval':assess(m,va,a.mode,256)}]};print(r,flush=True);elapsed=0
    for step in range(1,a.steps+1):
        m.train();t=time.perf_counter();ix=torch.randint(len(tr),(8,),generator=g);off=torch.randint(193,(8,1),generator=g);x=tr[ix[:,None],off+torch.arange(72)].long();opt.zero_grad(set_to_none=True)
        with torch.autocast('cpu',dtype=torch.bfloat16):loss=objective(m,x,a.mode)
        loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),1.);opt.step();elapsed+=time.perf_counter()-t
        if step%32==0 or step==a.steps:
            row={'step':step,'primary_targets':step*512,'train_seconds':elapsed,'eval':assess(m,va,a.mode,256)};r['history'].append(row);print(row,flush=True);Path(str(path)+'.json').write_text(json.dumps(r,indent=2));torch.save(m.state_dict(),str(path)+'.pt')
if __name__=='__main__':main()
