"""Run only the supplied 1024 reference SamplerZ known-answer vectors."""
import sys
from pathlib import Path

if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parent / 'solmae-ref'))
    import test_all_partial_OK as tests
    tests.sampler_KAT512 = []
    if len(tests.sampler_KAT1024) != 2048 or not tests.test_samplerz_KAT(None, None):
        raise SystemExit('FAIL reference SamplerZ')
    print('PASS reference SamplerZ 2048/2048')
