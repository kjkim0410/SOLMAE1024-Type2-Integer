"""Shared-basis integration test. Run from the project root with Python 3.10+."""
import sys
from pathlib import Path
from decimal import Decimal

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / d) for d in
                ('solmae-full-integer','solmae-ref')]
from params import Params, SOLMAE_D
from fft_constants import roots_dict
from fft_roots_fxp_constants import ROOTS_RAW
from fft_fxp_strict import fft_fxp, ifft_fxp
from s_keygen_fxp_strict import SIGWIDTH_Q34, SMOOTH_Q48, derive_fxp_key_from_basis
from samplerz_fxp_strict import SIGMA_Q52
from solmae_fxp_strict import sign_fxp_strict
from solmae import sign, verify
from s_keygen import keygen
from compare_three_solmae import Implementation

def check(condition, label):
    if not condition:
        raise AssertionError(label)

def main():
    p = Params[SOLMAE_D]
    check(SOLMAE_D == 1024 and p['sig_bytelen'] == 1375, 'parameters')
    for k, bits, value in [('signature_width',34,SIGWIDTH_Q34),
                           ('smoothing',48,SMOOTH_Q48),
                           ]:
        check(round(Decimal(str(p[k])) * 2**bits) == value, k)
    check(SIGMA_Q52 == SMOOTH_Q48 << 4, "shared eta")
    check(ROOTS_RAW[1024] == [(round(z.real*2**61), round(z.imag*2**61))
                               for z in roots_dict[1024]], 'FFT roots')
    x = [(i*17)%101-50 for i in range(1024)]
    check([round(v.raw / 2**v.frac) for v in ifft_fxp(fft_fxp(x))] == x, 'FFT')
    print('PASS parameters, Q61 roots and 1024-point FFT round trip')
    sk, pk = keygen()
    check(len(pk.h) == 1024, 'public key')
    from ntrugen import karamul
    lhs = [a-b for a,b in zip(karamul(sk.f,sk.G),karamul(sk.g,sk.F))]
    check(lhs == [12289]+[0]*1023, "NTRU equation")
    print("PASS exact NTRU basis equation")
    strict = derive_fxp_key_from_basis(sk.f, sk.g, sk.F, sk.G)
    with Implementation('v4') as v4:
        v4.kg = lambda: (sk, pk)
        fixed, _ = v4.keygen()
        for name, signer, key in [('ref',sign,sk), ('v4',v4.sign,fixed),
                                  ('v5',sign_fxp_strict,strict)]:
            for msg in (b'', b'SOLMAE-1024', bytes(range(256))*4):
                sig = signer(key, msg)
                check(len(sig)==1375 and sig[0]==0x3A and verify(pk,msg,sig), name)
                check(not verify(pk,msg+b'!',sig), 'changed message')
                for bad in (b'', sig[:-1], sig+b'!', b'\x39'+sig[1:],
                            sig[:41]+bytes(1334), sig[:1]+bytes([sig[1]^1])+sig[2:],
                            sig[:41]+bytes([sig[41]^64])+sig[42:]):
                    check(not verify(pk,msg,bad), 'changed signature')
            print(f'PASS {name}: 3 valid signatures, 24 invalid cases rejected')

if __name__ == '__main__':
    main()
