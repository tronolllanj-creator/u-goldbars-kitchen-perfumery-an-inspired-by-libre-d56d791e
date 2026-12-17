import os
import sys

TEXT = "Original blend inspired by Libre's public notes (not the proprietary formula)\nTop\n0.2 g lavender oil\n0.1 g mandarin oil\n0.1 g blackcurrant oil\n0.1 g petitgrain oil\nHeart\n0.1 g lavender oil\n0.2 g orange blossom oil\n0.1 g jasmine oil\nBase\n0.2 g musk oil\n0.1 g vanilla oil\n0.2 g cedar oil\n0.1 g ambergris oil\n8.5 g perfumer's alcohol\n1. Weigh each oil and the alcohol into a clean glass bottle.\n2. Cap and shake gently for thirty seconds.\n3. Store in a cool dark place and macerate for seven days.\n4. Filter through coffee paper before use.\nPatch test: Apply a trace to inner forearm and wait twenty-four hours for irritation."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + 'entry.txt'
    content = TEXT + '\n'
    if not (1 <= len(content) <= 800 and content.strip()):
        raise ValueError('validation failed')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    print(out_path, len(content))

if __name__ == '__main__':
    main()
