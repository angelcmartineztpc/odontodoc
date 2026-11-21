import re, os, subprocess
from xml.sax.saxutils import escape
Y='y'
def rd(p): return open(os.path.join(Y,p),encoding='utf8').read()
def wr(p,s): open(os.path.join(Y,p),'w',encoding='utf8').write(s)
os.remove(os.path.join(Y,'word/logo.svg')) if os.path.exists(os.path.join(Y,'word/logo.svg')) else None

# ---- styles: article look (Times New Roman, black, 11 pt)
s=rd('word/styles.xml')
NORMAL=('<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
 '<w:pPr><w:spacing w:before="0" w:after="120" w:line="276" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr>'
 '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>'
 '<w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>')
H1=('<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
 '<w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="360" w:after="120" w:line="276" w:lineRule="auto"/>'
 '<w:jc w:val="left"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
 '<w:b/><w:bCs/><w:caps/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>')
H2=('<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
 '<w:uiPriority w:val="9"/><w:unhideWhenUsed/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="240" w:after="80" w:line="276" w:lineRule="auto"/>'
 '<w:jc w:val="left"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
 '<w:b/><w:bCs/><w:i/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>')
for sid,new in [('Normal',NORMAL),('Heading1',H1),('Heading2',H2)]:
    pat=r'<w:style [^>]*w:styleId="%s".*?</w:style>'%sid
    assert re.search(pat,s,re.S), sid
    s=re.sub(pat,lambda m:new,s,count=1,flags=re.S)
wr('word/styles.xml',s)

# ---- document body
d=rd('word/document.xml')
d=d.replace('w:line="360" w:lineRule="auto"','w:line="276" w:lineRule="auto"')
d=d.replace('w:ascii="Arial" w:hAnsi="Arial"','w:ascii="Times New Roman" w:hAnsi="Times New Roman"')
assert d.count('[PENDIENTE DE AGREGAR]')==2
d=d.replace('[PENDIENTE DE AGREGAR]','211E74299@alumno.ujat.mx',1)
d=d.replace('[PENDIENTE DE AGREGAR]','+52 914 122 4244',1)

# keywords with bold label
m=re.search(r'<w:p>(?:(?!</w:p>).)*?Palabras clave:(?:(?!</w:p>).)*?</w:p>',d,re.S)
assert m
kwtext=re.search(r'Palabras clave: (.*?)</w:t>',m.group(0),re.S).group(1)
newkw=('<w:p><w:pPr><w:spacing w:before="200" w:after="200" w:line="276" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr>'
 '<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">Palabras clave: </w:t></w:r>'
 '<w:r><w:t xml:space="preserve">'+kwtext+'</w:t></w:r></w:p>')
d=d.replace(m.group(0),newkw,1)

# cover logos: UJAT + DACS, SVG with PNG fallback, side by side
def inline(idn, name, rid_png, rid_svg, w_px, h_px, h_cm, descr):
    H=int(h_cm*360000); W=int(H*w_px/h_px)
    return ('<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
     f'<wp:extent cx="{W}" cy="{H}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
     f'<wp:docPr id="{idn}" name="{name}" descr="{descr}"/>'
     '<wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
     '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
     '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
     f'<pic:nvPicPr><pic:cNvPr id="{idn}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr>'
     f'<pic:blipFill><a:blip r:embed="{rid_png}"><a:extLst><a:ext uri="{{96DAC541-7B7A-43D3-8B79-37D633B846F1}}">'
     f'<asvg:svgBlip xmlns:asvg="http://schemas.microsoft.com/office/drawing/2016/SVG/main" r:embed="{rid_svg}"/></a:ext></a:extLst></a:blip>'
     '<a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
     f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{W}" cy="{H}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
     '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')
logo=('<w:p><w:pPr><w:spacing w:before="0" w:after="360"/><w:jc w:val="center"/></w:pPr>'
 + inline(101,'Logotipo UJAT','rIdLogoPng','rIdLogoSvg',1200,1600,4.2,'Escudo de la Universidad Juárez Autónoma de Tabasco')
 + '<w:r><w:t xml:space="preserve">      </w:t></w:r>'
 + inline(102,'Logotipo DACS','rIdDacsPng','rIdDacsSvg',1200,1542,4.2,'Logotipo de la División Académica de Ciencias de la Salud')
 + '</w:p>')
mlogo=re.search(r'<w:p><w:pPr><w:spacing w:after="480"/><w:jc w:val="center"/></w:pPr><w:r><w:rPr>(?:(?!</w:p>).)*?\[LOGOTIPO INSTITUCIONAL\]</w:t></w:r></w:p>',d,re.S)
assert mlogo, 'logo placeholder'
d=d.replace(mlogo.group(0),logo,1)

# sectPr: running header (default) + empty first-page header; no header/footer on cover
sect_add=('<w:headerReference w:type="default" r:id="rIdHdrDef"/><w:headerReference w:type="first" r:id="rIdHdrFirst"/>')
d=d.replace('<w:footerReference','%s<w:footerReference'%sect_add,1)
d=d.replace('<w:docGrid','<w:titlePg/><w:docGrid',1)
wr('word/document.xml',d)

# relationships
rels=rd('word/_rels/document.xml.rels')
rels=rels.replace('</Relationships>',
 '<Relationship Id="rIdLogoPng" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/logo_ujat.png"/>'
 '<Relationship Id="rIdLogoSvg" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/logo_ujat.svg"/>'
 '<Relationship Id="rIdDacsPng" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/logo_dacs.png"/>'
 '<Relationship Id="rIdDacsSvg" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/logo_dacs.svg"/>'
 '<Relationship Id="rIdHdrDef" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>'
 '<Relationship Id="rIdHdrFirst" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header2.xml"/></Relationships>')
wr('word/_rels/document.xml.rels',rels)

# headers
NS='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
wr('word/header1.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
 f'<w:hdr {NS}><w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="000000"/></w:pBdr><w:spacing w:after="0"/><w:jc w:val="right"/></w:pPr>'
 '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:i/><w:sz w:val="18"/></w:rPr>'
 '<w:t xml:space="preserve">Suárez Martínez C. · Rehabilitación oral completa en paciente con bruxismo</w:t></w:r></w:p></w:hdr>')
wr('word/header2.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
 f'<w:hdr {NS}><w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p></w:hdr>')

# footer: Times font
f=rd('word/footer1.xml').replace('w:ascii="Arial" w:hAnsi="Arial"','w:ascii="Times New Roman" w:hAnsi="Times New Roman"')
wr('word/footer1.xml',f)

# content types
ct=rd('[Content_Types].xml')
ct=ct.replace('<Default Extension="rels"','<Default Extension="png" ContentType="image/png"/><Default Extension="svg" ContentType="image/svg+xml"/><Default Extension="rels"',1)
ct=ct.replace('</Types>',
 '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
 '<Override PartName="/word/header2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/></Types>')
wr('[Content_Types].xml',ct)
print('built')
