import torch
from torch import nn
import torch.nn.functional as F
HORIZONS=(1,2,4,8)
def lag(x,k):
    if k==0:return x
    if k>=x.shape[1]:return torch.zeros_like(x)
    return F.pad(x[:,:-k],(0,0,k,0))
class ContextBlock(nn.Module):
    def __init__(self,d,h,dilation):
        super().__init__();self.dilation=dilation
        self.norm=nn.LayerNorm(d);self.kernel=nn.Parameter(torch.randn(3,d)*.05);self.global_scale=nn.Parameter(torch.zeros(d))
        self.up=nn.Linear(d,2*h);self.down=nn.Linear(h,d)
    def forward(self,x):
        z=self.norm(x);k=self.dilation
        z=z+sum(self.kernel[i]*lag(z,(i+1)*k) for i in range(3))+self.global_scale.tanh()*(z.float().cumsum(1)/torch.arange(1,z.shape[1]+1,device=z.device)[None,:,None])
        a,b=self.up(z).chunk(2,-1)
        return x+self.down(F.silu(a)*b)
class Parallax(nn.Module):
    def __init__(self,d=512,h=1984):
        super().__init__();self.emb=nn.Embedding(256,d);nn.init.normal_(self.emb.weight,std=.03)
        self.local=nn.Linear(2*d,d)
        self.blocks=nn.ModuleList(ContextBlock(d,h,k) for k in (1,2,4));self.norm=nn.LayerNorm(d)
        self.head=nn.Linear(d,4*256);self.gate=nn.Linear(d,4)
        nn.init.zeros_(self.gate.weight);self.gate.bias.data.copy_(torch.tensor([2.,0.,0.,0.]))
    def features(self,x):
        z=self.emb(x);z=z+self.local(torch.cat((z,lag(z,1)),-1))
        for block in self.blocks:z=block(z)
        return self.norm(z)
    def forward(self,x,mode='revision',details=False):
        z=self.features(x);heads=self.head(z).float().reshape(*z.shape[:2],4,256);g=self.gate(z).float()
        if mode in ('aux','current'):
            logits=heads[:,:,0];w=None
        elif mode=='plain':
            w=g.softmax(-1);logits=(w[...,None]*heads).sum(-2)
        elif mode in ('revision','uniform','shuffled'):
            aligned=torch.stack([lag(heads[:,:,i],h-1) for i,h in enumerate(HORIZONS)],2)
            valid=torch.arange(x.shape[1],device=x.device)[:,None]>=torch.tensor(HORIZONS,device=x.device)[None,:]-1
            if mode=='uniform':g=torch.zeros_like(g);g[:,:,0]=2.
            if mode=='shuffled':g=lag(g,1)
            w=g.masked_fill(~valid[None],-torch.inf).softmax(-1);logits=(aligned*w[...,None]).sum(-2)
        else:raise ValueError(mode)
        return (logits,heads,w) if details else logits

def objective(model,x,mode):
    n=x.shape[1]-8
    logits,heads,w=model(x[:,:n],mode,True)
    main=F.cross_entropy(logits.flatten(0,1),x[:,1:n+1].flatten())
    hs=(1,1,1,1) if mode=='plain' else HORIZONS
    auxiliary=sum(F.cross_entropy(heads[:,:,i].reshape(-1,256),x[:,h:h+n].reshape(-1)) for i,h in enumerate(hs))/4
    return .7*main+.3*auxiliary
