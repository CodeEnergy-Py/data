import json,time,statistics,sys
from pathlib import Path
import torch
import torch.nn.functional as F
from model import Parallax,HORIZONS
from train import assess
P=Path(__file__).parent
class Stream:
    def __init__(self,m):
        self.m=m;self.i=0;self.prev=None;self.history=[[] for _ in m.blocks];self.sums=[None for _ in m.blocks];self.forecasts=[]
    @torch.no_grad()
    def step(self,x):
        m=self.m;z=m.emb(x);old=torch.zeros_like(z) if self.prev is None else self.prev;self.prev=z;z=z+m.local(torch.cat((z,old),-1));self.i+=1
        for k,b in enumerate(m.blocks):
            v=b.norm(z);history=self.history[k];a=v.clone()
            for j in range(3):
                lag=(j+1)*b.dilation
                if len(history)>=lag:a=a+b.kernel[j]*history[-lag]
            self.sums[k]=v.float().clone() if self.sums[k] is None else self.sums[k]+v.float()
            a=a+b.global_scale.tanh()*self.sums[k]/self.i
            history.append(v)
            if len(history)>3*b.dilation:history.pop(0)
            u,w=b.up(a).chunk(2,-1);z=z+b.down(F.silu(u)*w)
        z=m.norm(z);heads=m.head(z).float().reshape(-1,4,256);self.forecasts.append(heads);g=m.gate(z).float();aligned=[]
        for j,h in enumerate(HORIZONS):
            if len(self.forecasts)>=h:aligned.append(self.forecasts[-h][:,j])
            else:aligned.append(torch.zeros_like(heads[:,j]));g[:,j]=-torch.inf
        result=(g.softmax(-1)[...,None]*torch.stack(aligned,1)).sum(1)
        if len(self.forecasts)>7:self.forecasts.pop(0)
        return result

def load(mode,seed):
    m=Parallax();m.load_state_dict(torch.load(P/f'{mode}{seed}.pt',weights_only=True));return m.eval()
@torch.no_grad()
def main():
    torch.set_num_threads(4);_,va=torch.load(P/'samples.pt',weights_only=True);r=json.loads((P/'validation.json').read_text()) if (P/'validation.json').exists() else {}
    for seed in ([int(sys.argv[1])] if len(sys.argv)>1 else (42,123)):
        r.setdefault(str(seed),{})
        for mode in ([sys.argv[2]] if len(sys.argv)>2 else ('plain','aux','revision')):
            m=load(mode,seed);a={}
            # Disjoint from primary documents; the 256 and 1024 tests also use different documents.
            a['fresh256']=assess(m,va,mode,256,64,64);a['fresh1024']=assess(m,va,mode,1024,128,32)
            if mode=='revision':
                for ablation in ('current','uniform','shuffled'):
                    a[ablation]=assess(m,va,ablation,256,64,64)
                x=va[160:161,:129].long();full=m(x);s=Stream(m);stream=torch.stack([s.step(x[:,i]) for i in range(x.shape[1])],1)
                a['stream_max_logit_error']=(full-stream).abs().max().item();a['prefix_max_logit_error']=(m(x[:,:64])-full[:,:64]).abs().max().item()
                a['persistent_state_bytes']=sum(t.numel()*t.element_size() for t in [s.prev,*s.sums,*[t for h in s.history for t in h],*s.forecasts])
            r[str(seed)][mode]=a;print(seed,mode,a,flush=True);(P/'validation.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
