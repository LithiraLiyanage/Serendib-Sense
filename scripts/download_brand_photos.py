"""Save the credited Wikimedia Commons images locally for offline demos."""
from pathlib import Path
from urllib.request import Request, urlopen

TARGET = Path(__file__).resolve().parents[1] / 'frontend/public/brand'
PHOTOS = {
    'sigiriya.jpg': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8e/Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg/1280px-Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg',
    'ella.jpg': 'https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/Nine_Arch_Bridge_in_Ella.jpg/1280px-Nine_Arch_Bridge_in_Ella.jpg',
}
TARGET.mkdir(parents=True, exist_ok=True)
failed = False
for name, url in PHOTOS.items():
    path = TARGET / name
    if path.is_file():
        with path.open('rb') as f:
            if f.read(3) == b'\xff\xd8\xff':
                print('[OK] Already present:', name)
                continue
    try:
        req = Request(url, headers={'User-Agent': 'SerendibSense-Portfolio/1.0 (local educational demo; credited Wikimedia Commons photos)'})
        with urlopen(req, timeout=45) as response:
            data = response.read(10 * 1024 * 1024)
        if not data.startswith(b'\xff\xd8\xff') or not data.endswith(b'\xff\xd9'):
            raise ValueError('Response was not a complete JPEG')
        path.write_bytes(data)
        print('[OK]', name, len(data), 'bytes')
    except Exception as exc:
        failed = True
        print('[WARNING]', name, str(exc))
        print('Open this URL in your browser and save the JPEG as:', path)
        print(url)
if failed:
    print('The website still works with remote image or color fallback. Retry the failed image downloads before an offline demo.')
else:
    print('All brand photos ready for offline use.')
