import re
import unicodedata

def preprocess(teks):
    if not isinstance(teks, str):
        return ''
    
    # 1. Normalisasi unicode
    teks = unicodedata.normalize('NFKD', teks)
    teks = teks.encode('ascii', 'ignore').decode('ascii')
    
    # 2. Lowercase
    teks = teks.lower()
    
    # 3. Normalisasi obfuscation
    obfuscation_map = {
        'sl0t': 'slot', 'sl@t': 'slot',
        'g4cor': 'gacor', 'g4c0r': 'gacor',
        'gac0r' : 'gacor', 
        'j*di': 'judi', 'jud1': 'judi',
        'maxw1n': 'maxwin', 'maxw!n': 'maxwin',
        'dep0': 'depo', 'w1thdraw': 'withdraw',
        'w*d': 'wd', 'b0la': 'bola',
        'tog3l': 'togel', 'c4sino': 'casino',
    }
    for salah, benar in obfuscation_map.items():
        teks = teks.replace(salah, benar)
    
    # 4. Hapus URL
    teks = re.sub(r'http\S+|www\S+', '', teks)
    
    # 5. Hapus karakter spesial & emoji
    teks = re.sub(r'[^a-z0-9\s]', '', teks)
    
    # 6. Hapus spasi berlebih
    teks = re.sub(r'\s+', ' ', teks).strip()
    
    return teks