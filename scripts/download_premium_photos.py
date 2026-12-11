"""Download credited Wikimedia images locally; existing good JPEGs are preserved."""
from pathlib import Path
from urllib.request import Request, urlopen
import json
import time

TARGET = Path(__file__).resolve().parents[1] / 'frontend/public/brand'
PHOTOS = json.loads((TARGET/'premium-photos.json').read_text(encoding='utf-8'))
LIMIT = 30 * 1024 * 1024

def jpeg(data):
    return len(data) > 1024 and data.startswith(b'\xff\xd8') and data.rstrip().endswith(b'\xff\xd9')

failed = []
for photo in PHOTOS:
    dest = TARGET / (photo['id']+'.jpg')
    if dest.is_file() and jpeg(dest.read_bytes()):
        print('[EXISTS]', dest.name); continue
    for url in (photo['remote'], photo['original']):
        try:
            req = Request(url, headers={'User-Agent':'SerendibSense-Portfolio/2.0 (local educational demo; Wikimedia attribution included)'})
            with urlopen(req,timeout=70) as response:
                data = response.read(LIMIT+1)
            if len(data)>LIMIT or not jpeg(data):
                raise ValueError('Response is not a valid-size JPEG')
            temp = dest.with_suffix('.part')
            temp.write_bytes(data)
            temp.replace(dest)
            print('[OK]',dest.name, f'{len(data)/1024/1024:.2f} MiB')
            break
        except Exception as exc:
            print('[RETRY]',dest.name, str(exc))
            time.sleep(2)
    else:
        failed.append(photo['id'])
        print('[FAILED]',dest.name, 'Source:',photo['source'])
    time.sleep(1)
print(f'Available: {len(PHOTOS)-len(failed)}/{len(PHOTOS)}')
if failed:
    print('Retry later or download from the source pages and save using the expected filename. UI has remote and placeholder fallbacks.')
    raise SystemExit(1)
print('All destination photos available locally.')
