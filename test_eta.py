"""Deterministic regression checks for the new signing sampler, not official KATs."""
import sys, random, math
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root/d) for d in ('solmae-ref','solmae-full-integer')]
from samplerz import samplerz,approxexp
from samplerz_fxp_strict import samplerz_fxp,approxexp_q63,ONE,Fxp
from params import Params
def main():
    p=Params[1024]
    assert p['smoothing']==1.351 and 'sigmin' not in p and 'sigma' not in p
    assert approxexp(0,1)-1==approxexp_q63(0,ONE)-1==2**64-1
    for i in range(65537):
        x=math.log(2)*i/65536
        for threshold in (approxexp(x,1)-1,approxexp_q63(round(x*ONE),ONE)-1):
            assert 0<=threshold<2**64
    print('PASS 65537 reduced exponent inputs per backend including x=0')
    for j in [-11,-4,0,1,4,7,8]:
        a=random.Random(1024+j)
        b=random.Random(1024+j)
        samples=[samplerz(j/8,1.351,randombytes=a.randbytes) for _ in range(4096)]
        strict=[samplerz_fxp(Fxp(j,3),b.randbytes) for _ in range(4096)]
        assert samples==strict and a.getstate()==b.getstate()
    print('PASS 28672 paired scalar samples and random-stream states at 7 centers')
if __name__=='__main__': main()
