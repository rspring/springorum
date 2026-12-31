#!/usr/bin/env python3
"""Build a single LibreOffice Writer (.odt) document from all output-XX.txt/.md files.
Patched 30-12: accepts both .txt and .md sources (user renames in Kate);
heading uses the actual file basename."""
import glob
import os
import re
import zipfile
from datetime import datetime, timezone
from xml.sax.saxutils import escape

SRC = "/home/rudolf/Syncbox/Springorum/Resources/EA Höfken/1400-1700/Source"
OUT = os.path.join(SRC, "EA_Hoefken_Transkription.odt")

# ---------------------------------------------------------------- collect files
files = {}
for pat in ("output-*.txt", "output-*.md"):
    for f in glob.glob(os.path.join(SRC, pat)):
        m = re.fullmatch(r"output-(\d+)\.(?:txt|md)", os.path.basename(f))
        if m:
            files.setdefault(int(m.group(1)), f)

indices = sorted(files)
lo, hi = min(indices), max(indices)
missing = [i for i in range(lo, hi + 1) if i not in files]


# ---------------------------------------------------------------- text encoding
def esc(s):
    return escape(s)


def encode_line(line):
    """Encode one text line for ODF, representing whitespace per ODF rules
    (text:s / text:tab) so that indentation and multiple spaces survive."""
    parts = []
    pos = 0
    for m in re.finditer(r"[ \t]+", line):
        if m.start() > pos:
            parts.append(esc(line[pos:m.start()]))
        run = m.group(0)
        at_line_start = (m.start() == 0)
        k = 0
        while k < len(run):
            if run[k] == "\t":
                parts.append("<text:tab/>")
                k += 1
            else:
                j = k
                while j < len(run) and run[j] == " ":
                    j += 1
                n = j - k
                if at_line_start:
                    parts.append('<text:s text:count="%d"/>' % n if n > 1 else "<text:s/>")
                elif n == 1:
                    parts.append(" ")
                else:
                    parts.append(" ")  # first space literal
                    parts.append('<text:s text:count="%d"/>' % (n - 1) if n - 1 > 1 else "<text:s/>")
                k = j
        pos = m.end()
    if pos < len(line):
        parts.append(esc(line[pos:]))
    return "".join(parts)


def blocks_to_paras(text):
    """Split OCR text into paragraphs (blank-line separated); keep single
    newlines inside a paragraph as <text:line-break/>."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    paras = []
    for block in re.split(r"\n[ \t]*\n", text):
        lines = block.split("\n")
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        if not lines:
            continue
        parts = []
        for i, line in enumerate(lines):
            if i:
                parts.append("<text:line-break/>")
            parts.append(encode_line(line.rstrip()))
        paras.append("".join(parts))
    return paras


def book_page(text):
    """Detect a leading '- N -' book page number."""
    m = re.match(r"[ \t]*-[ \t]*(\d+)[ \t]*-[ \t]*(\n|$)", text)
    return m.group(1) if m else None


# ---------------------------------------------------------------- build body
body = []
body.append('<text:p text:style-name="Title">Beiträge zur Geschichte der Familie '
            'Springorum bis zum Jahre 1700</text:p>')
body.append('<text:p text:style-name="Subtitle">von Staatsanwaltschaftsrat Dr. Höfken</text:p>')
body.append('<text:p text:style-name="Info">Transkription der Scan-Seiten output-%02d '
            'bis output-%02d</text:p>' % (lo, hi))
info = "%d Dateien vorhanden" % len(indices)
if missing:
    info += "; fehlend: " + ", ".join("output-%02d.txt" % i for i in missing)
body.append('<text:p text:style-name="Info">%s</text:p>' % esc(info))
body.append('<text:p text:style-name="Info">Erstellt am %s</text:p>'
            % datetime.now().strftime("%d.%m.%Y"))

for i in range(lo, hi + 1):
    fname = "output-%02d.txt" % i
    if i in files:
        with open(files[i], encoding="utf-8") as fh:
            text = fh.read()
        bp = book_page(text)
        heading = os.path.basename(files[i]) + (" — Buchseite %s" % bp if bp else "")
        body.append('<text:p text:style-name="FileHeading">%s</text:p>' % esc(heading))
        for p in blocks_to_paras(text):
            body.append('<text:p text:style-name="Text_20_body">%s</text:p>' % p)
    else:
        body.append('<text:p text:style-name="FileHeading">%s</text:p>' % esc(fname))
        body.append('<text:p text:style-name="Placeholder">'
                    '[Diese Datei fehlt — keine Transkription vorhanden.]</text:p>')

# ---------------------------------------------------------------- XML documents
NS = ('xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
      'xmlns:text="urn:oasis:names:tc:opendocument:xmlns:text:1.0" '
      'xmlns:style="urn:oasis:names:tc:opendocument:xmlns:style:1.0" '
      'xmlns:fo="urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0" '
      'xmlns:svg="urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0"')

CONTENT_XML = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<office:document-content %s office:version="1.2">\n'
               '<office:body><office:text>\n' % NS
               + "\n".join(body) +
               '\n</office:text></office:body>\n</office:document-content>\n')

STYLES_XML = '''<?xml version="1.0" encoding="UTF-8"?>
<office:document-styles ''' + NS + ''' office:version="1.2">
<office:font-face-decls>
 <style:font-face style:name="Liberation Serif" svg:font-family="&apos;Liberation Serif&apos;, serif" style:font-family-generic="roman" style:font-pitch="variable"/>
</office:font-face-decls>
<office:styles>
 <style:style style:name="Standard" style:family="paragraph" style:class="text">
  <style:text-properties style:font-name="Liberation Serif" fo:font-size="11pt"/>
 </style:style>
 <style:style style:name="Title" style:family="paragraph" style:parent-style-name="Standard">
  <style:paragraph-properties fo:text-align="center" fo:margin-top="3cm" fo:margin-bottom="0.5cm"/>
  <style:text-properties fo:font-size="24pt" fo:font-weight="bold"/>
 </style:style>
 <style:style style:name="Subtitle" style:family="paragraph" style:parent-style-name="Standard">
  <style:paragraph-properties fo:text-align="center" fo:margin-bottom="1.5cm"/>
  <style:text-properties fo:font-size="14pt" fo:font-style="italic"/>
 </style:style>
 <style:style style:name="Info" style:family="paragraph" style:parent-style-name="Standard">
  <style:paragraph-properties fo:text-align="center" fo:margin-bottom="0.15cm"/>
  <style:text-properties fo:font-size="10pt" fo:font-style="italic" fo:color="#555555"/>
 </style:style>
 <style:style style:name="FileHeading" style:family="paragraph" style:parent-style-name="Standard" style:default-outline-level="2">
  <style:paragraph-properties fo:break-before="page" fo:margin-bottom="0.5cm" fo:keep-with-next="always"/>
  <style:text-properties fo:font-size="13pt" fo:font-weight="bold" fo:color="#444444"/>
 </style:style>
 <style:style style:name="Text_20_body" style:family="paragraph" style:parent-style-name="Standard" style:class="text">
  <style:paragraph-properties fo:margin-bottom="0.25cm" fo:text-align="left"/>
  <style:text-properties fo:font-size="11pt"/>
 </style:style>
 <style:style style:name="Placeholder" style:family="paragraph" style:parent-style-name="Standard">
  <style:paragraph-properties fo:margin-bottom="0.25cm"/>
  <style:text-properties fo:font-style="italic" fo:color="#888888"/>
 </style:style>
</office:styles>
<office:automatic-styles>
 <style:page-layout style:name="pm1">
  <style:page-layout-properties fo:page-width="21cm" fo:page-height="29.7cm" style:print-orientation="portrait" fo:margin-top="2cm" fo:margin-bottom="2cm" fo:margin-left="2.5cm" fo:margin-right="2.5cm"/>
 </style:page-layout>
</office:automatic-styles>
<office:master-styles>
 <style:master-page style:name="Standard" style:page-layout-name="pm1"/>
</office:master-styles>
</office:document-styles>
'''

META_XML = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<office:document-meta xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:meta="urn:oasis:names:tc:opendocument:xmlns:meta:1.0" office:version="1.2">\n'
            '<office:meta>\n'
            '<dc:title>Beiträge zur Geschichte der Familie Springorum bis zum Jahre 1700 — Transkription</dc:title>\n'
            '<meta:generator>Vibe ODT builder (Python)</meta:generator>\n'
            '<meta:creation-date>%s</meta:creation-date>\n'
            '</office:meta>\n</office:document-meta>\n'
            % datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"))

MANIFEST_XML = '''<?xml version="1.0" encoding="UTF-8"?>
<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.2">
 <manifest:file-entry manifest:full-path="/" manifest:media-type="application/vnd.oasis.opendocument.text"/>
 <manifest:file-entry manifest:full-path="content.xml" manifest:media-type="text/xml"/>
 <manifest:file-entry manifest:full-path="styles.xml" manifest:media-type="text/xml"/>
 <manifest:file-entry manifest:full-path="meta.xml" manifest:media-type="text/xml"/>
</manifest:manifest>
'''

# ---------------------------------------------------------------- write zip
with zipfile.ZipFile(OUT, "w") as z:
    zi = zipfile.ZipInfo("mimetype")
    zi.compress_type = zipfile.ZIP_STORED
    z.writestr(zi, "application/vnd.oasis.opendocument.text")
    for name, data in (("content.xml", CONTENT_XML),
                       ("styles.xml", STYLES_XML),
                       ("meta.xml", META_XML),
                       ("META-INF/manifest.xml", MANIFEST_XML)):
        zi = zipfile.ZipInfo(name)
        zi.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(zi, data)

print("written:", OUT)
print("files included:", len(indices), "missing:", missing)
print("size:", os.path.getsize(OUT), "bytes")
