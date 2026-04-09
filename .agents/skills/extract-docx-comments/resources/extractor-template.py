"""
Boilerplate: Trích xuất Comments + Tracked Changes + Comment Map từ .docx
Chạy qua: python3 - << 'PYEOF' ... PYEOF
"""
import zipfile
import xml.etree.ElementTree as ET
from docx import Document
import re

DOCX_PATH = "/path/to/file.docx"  # ← thay đường dẫn thực tế

NS = {
    "w":   "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "w14": "http://schemas.microsoft.com/office/word/2010/wordml",
}

# ── 1. Comments ────────────────────────────────────────────────────────────────
comments = {}

with zipfile.ZipFile(DOCX_PATH) as z:
    if "word/comments.xml" not in z.namelist():
        print("❌ File không có comments.xml")
    else:
        root = ET.fromstring(z.read("word/comments.xml"))
        for c in root.findall("w:comment", NS):
            cid    = c.get(f'{{{NS["w"]}}}id')
            author = c.get(f'{{{NS["w"]}}}author', "")
            date   = c.get(f'{{{NS["w"]}}}date', "")[:10]   # YYYY-MM-DD
            texts  = [r.text or "" for r in c.iter(f'{{{NS["w"]}}}t')]
            comments[cid] = {
                "author": author,
                "date":   date,
                "text":   " ".join(texts).strip(),
            }

print(f"📋 Tìm thấy {len(comments)} comments\n")

doc = Document(DOCX_PATH)
strikes = []
highlights = []
colored_texts = []
tracked = []
comment_map = {}

def scan_paragraphs(paragraphs, source="paragraph"):
    for para in paragraphs:
        para_context = para.text[:200].replace('\n', ' ')
        
        # Scan comments map
        xml_str = para._element.xml
        ids = re.findall(r'w:id="(\d+)"', xml_str) 
        for cid in ids:
            comment_map[cid] = (source, para_context)
            
        if not para.text.strip():
            continue

        # Runs attributes
        for run in para.runs:
            text = run.text.strip()
            if not text: continue
            
            # Strikes
            if run.font.strike:
                strikes.append({"text": text, "context": para_context, "source": source})
            
            # Highlights
            if run.font.highlight_color is not None:
                highlights.append({"text": text, "color": str(run.font.highlight_color), "context": para_context, "source": source})
                
            # Colored text
            colors = run._element.xpath('w:rPr/w:color/@w:val')
            if colors:
                c = colors[0]
                # Red-ish colors usually indicate reviewer changes
                if c.upper() in ['EE0000', 'FF0000', 'C00000', 'RED'] or c.startswith('FF00'):
                    colored_texts.append({"text": text, "color": c, "context": para_context, "source": source})
                    
        # Tracked changes
        dels = para._element.xpath('.//w:delText')
        for d in dels:
            if d.text and d.text.strip():
                tracked.append({"type": "DELETE", "text": d.text.strip(), "context": para_context, "source": source})
                
        inss = para._element.xpath('.//w:ins//w:t')
        for i in inss:
            if i.text and i.text.strip():
                tracked.append({"type": "INSERT", "text": i.text.strip(), "context": para_context, "source": source})

scan_paragraphs(doc.paragraphs, "paragraph")
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            scan_paragraphs(cell.paragraphs, "table")

print(f"🔗 Map được {len(comment_map)} comment → đoạn văn")
print(f"✂️  Tìm thấy {len(strikes)} đoạn gạch bỏ, {len(tracked)} tracked changes")
print(f"🟡 Tìm thấy {len(highlights)} đoạn highlight, 🔴 {len(colored_texts)} colored runs\n")
print("=" * 70)

# Output Comments
for cid in sorted(comments.keys(), key=lambda x: int(x)):
    info = comments[cid]
    loc  = comment_map.get(cid)
    loc_type = loc[0] if loc else "?"
    loc_text = loc[1] if loc else "(không map được)"
    comment_text = info["text"] if info["text"] else "[trống]"

    print(f"[C{cid}] {info['author']} – {info['date']}")
    print(f"  Vị trí ({loc_type}): \"{loc_text}\"")
    print(f"  Nội dung: {comment_text}\n")

if strikes:
    print("=" * 70, "\nTRACKED CHANGES (gạch bỏ manual):")
    for s in strikes:
        print(f"  [S] ({s['source']}) Gạch bỏ: \"{s['text']}\"")
        print(f"      Ngữ cảnh: \"{s['context']}\"")

if tracked:
    print("\n" + "=" * 70, "\nTRACKED CHANGES (w:ins / w:del):")
    for t in tracked:
        print(f"  [{t['type']}] ({t['source']}): \"{t['text']}\"")
        print(f"      Ngữ cảnh: \"{t['context']}\"")
        
if highlights:
    print("\n" + "=" * 70, "\nHIGHLIGHTS:")
    for h in highlights:
        print(f"  [H] ({h['source']}) [{h['color']}]: \"{h['text']}\"")
        print(f"      Ngữ cảnh: \"{h['context']}\"")

if colored_texts:
    print("\n" + "=" * 70, "\nCOLORED TEXT:")
    for c in colored_texts:
        print(f"  [CR] #{c['color']} ({c['source']}): \"{c['text']}\"")
        print(f"       Ngữ cảnh: \"{c['context']}\"")

