"""index.html に出てくる字だけのフォントを Google Fonts から取り直す。問題や文言に新しい字を足したら実行する。
使い方: python3 build-fonts.py"""
import glob, os, re, urllib.parse, urllib.request
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
s = open("index.html", encoding="utf-8").read()
chars = "".join(sorted(set(c for c in s if ord(c) > 126) | set(map(chr, range(32, 127))) | set(map(chr, range(0x3041, 0x3097)))))
parts = [chars[i:i + 400] for i in range(0, len(chars), 400)]
out, new = [], {}
for fam, ws in [("Klee One", "400;600"), ("Zen Maru Gothic", "500;700")]:
    for n, p in enumerate(parts):
        u = "https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(fam) + f":wght@{ws}&display=swap&text=" + urllib.parse.quote(p)
        css = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA})).read().decode()
        for b in re.findall(r"@font-face\s*{(.*?)}", css, re.S):
            w = re.search(r"font-weight:\s*(\d+)", b).group(1); src = re.search(r"url\((https://fonts\.gstatic\.com/[^)]+)\)", b).group(1)
            d = urllib.request.urlopen(urllib.request.Request(src, headers={"User-Agent": UA})).read(); assert d[:4] == b"wOF2"
            f = fam.replace(" ", "") + f"-{w}-{n}.woff2"; new[f] = d
            out.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:swap;src:url({f}) format("woff2");unicode-range:{",".join(f"U+{ord(c):X}" for c in p)}}}')
assert len(out) == 4 * len(parts)
for f in glob.glob("fonts/*.woff2"): os.remove(f)
for f, d in new.items(): open("fonts/" + f, "wb").write(d)
open("fonts/fonts.css", "w").write("\n".join(out) + "\n")
print(len(chars), "字", sum(map(len, new.values())) // 1024, "KB")
