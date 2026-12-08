# -*- coding: utf-8 -*-
"""docx -> md 转换器：图片另存为「文档名_下标.扩展名」并以相对路径插入；保留表格/标题层级/红字/加粗。
用法: python -X utf8 docx转md.py [docx文件或文件夹...]  (不传参数则转换 课后练习题 与 每日成果测试 全部)
"""
import os, sys
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.shared import RGBColor
from docx.oxml.ns import qn
RED = RGBColor(0xFF,0,0)

def convert(src):
    doc = Document(src)
    folder = os.path.dirname(src)
    name = os.path.splitext(os.path.basename(src))[0]
    demote = os.path.basename(folder) == "每日成果测试"  # 自测题标题降级为加粗段落
    img = [0]
    def para_md(p):
        parts = []
        for r in p.runs:
            t = r.text.replace("\n", "  \n")
            if t:
                if r.bold: t = f"**{t}**"
                if r.font.color and r.font.color.rgb == RED:
                    t = f'<span style="color:red">{t}</span>'
                parts.append(t)
            for blip in r._element.findall(".//"+qn("a:blip")):
                rid = blip.get(qn("r:embed"))
                if not rid: continue
                part = doc.part.related_parts[rid]
                ext = os.path.splitext(str(part.partname))[1] or ".png"
                img[0] += 1
                fn = f"{name}_{img[0]}{ext}"
                with open(os.path.join(folder, fn), "wb") as f:
                    f.write(part.blob)
                parts.append(f"![{name}_{img[0]}]({fn})")
        text = "".join(parts) if parts else p.text
        s = p.style.name or ""
        for lv in (1,2,3):
            if s in (f"Heading {lv}", f"标题 {lv}"):
                return ("**"+text+"**") if demote else "#"*lv+" "+text
        if s.startswith(("Heading","标题")):
            return ("**"+text+"**") if demote else "#### "+text
        return text
    lines = []
    for child in doc.element.body.iterchildren():
        if child.tag.endswith("}p"):
            lines.append(para_md(Paragraph(child, doc)))
        elif child.tag.endswith("}tbl"):
            tbl = Table(child, doc)
            rows = []
            for row in tbl.rows:
                cells = []
                for c in row.cells:
                    ct = "<br>".join(para_md(p) for p in c.paragraphs).replace("|","\\|").strip()
                    cells.append(ct)
                rows.append(cells)
            if rows:
                lines.append("| " + " | ".join(rows[0]) + " |")
                lines.append("|" + "---|"*len(rows[0]))
                for r in rows[1:]:
                    lines.append("| " + " | ".join(r) + " |")
            lines.append("")
    out, blank = [], 0
    for l in lines:
        if l.strip()=="":
            blank += 1
            if blank>1: continue
        else: blank = 0
        out.append(l)
    dst = src[:-5]+".md"
    with open(dst,"w",encoding="utf-8") as f:
        f.write("\n".join(out).strip()+"\n")
    print(f"{src} -> md (图片{img[0]}张)")

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        args = ["课后练习题","每日成果测试"]
    for a in args:
        if os.path.isdir(a):
            for dp,_,fs in os.walk(a):
                for fn in sorted(fs):
                    if fn.endswith(".docx") and not fn.startswith("~$"):
                        convert(os.path.join(dp,fn))
        elif a.endswith(".docx"):
            convert(a)
