import sys
from collections import Counter


def read_fasta(path):
    name = None
    parts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                if name is not None:
                    yield name, ''.join(parts).upper()
                name, parts = line[1:], []
            elif line:
                parts.append(line)
    if name is not None:
        yield name, ''.join(parts).upper()


if __name__ == '__main__':
    for name, seq in read_fasta(sys.argv[1]):
        counts = Counter(seq)
        gc = 100 * (counts['G'] + counts['C']) / len(seq) if seq else 0
        print('Sequence:', name)
        print('Length:', len(seq))
        print(f'GC content: {gc:.2f}%')
        print('Composition:', dict(counts))
        print()
