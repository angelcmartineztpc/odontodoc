# Proyecto: Reporte de caso clínico — Rehabilitación oral completa en paciente con bruxismo

## Contexto
- Autora: Citlaly Suarez Martinez · Matrícula 211E74299 · 211E74299@alumno.ujat.mx · +52 914 122 4244
- Licenciatura en Cirujano Dentista, División Académica de Ciencias de la Salud (DACS), UJAT, Villahermosa, Tabasco.
- Asesor: Dr. Jonathan Yair Vázquez Ruiz (confirmar si cambia).
- Documento académico tipo artículo/reporte de caso. Idioma: español. Citas: Vancouver numérico.
- Entregable vigente: `entregables/Reporte_caso_clinico_bruxismo_Citlaly_Suarez.docx`.

## Reglas de trabajo (pedidas por la usuaria)
1. Solo información de fuentes científicas reales y verificables (PubMed, revistas indexadas). No inventar datos, cifras ni referencias.
2. Cada dato del texto debe salir de una fuente verificada; si no se puede verificar, no se incluye.
3. Tono académico y objetivo. La Introducción se centra en la condición (bruxismo severo), no en el tratamiento.
4. Los datos clínicos del paciente los proporciona la usuaria; no inventarlos. Corregir solo erratas evidentes y avisar.

## Estado de las secciones
| Sección | Estado |
|---|---|
| Portada (logos UJAT + DACS en SVG, datos completos) | Hecha |
| Resumen + palabras clave | Hecho |
| Introducción (4 párrafos) | Hecha |
| Objetivo | Hecho |
| Presentación del caso — 1. Ficha de identificación | Texto de la usuaria. Pendiente: confirmar nombre de la clínica ("Florentino Izquierdo Ovando") y completar la frase "Refiere alimentación balanceada y regular, higiene oral." |
| Material y método | Texto de la usuaria (impresiones con alginato, yeso tipo III) |
| Desarrollo del tratamiento, Resultados, Discusión, Conclusión | En blanco, a la espera de la usuaria |
| Referencias | 10 referencias verificadas (abajo) |

Siguiente paso anunciado por la usuaria: aplicar "observaciones" (probablemente del asesor) que todavía no ha compartido.

## Referencias verificadas en PubMed (el 18-nov-2026, ficha y resumen leídos)
1. Lobbezoo F et al. Bruxism defined and graded: an international consensus. J Oral Rehabil. 2013;40(1):2-4. doi:10.1111/joor.12011. PMID 23121262
2. Lobbezoo F et al. International consensus on the assessment of bruxism: Report of a work in progress. J Oral Rehabil. 2018;45(11):837-844. doi:10.1111/joor.12663. PMID 29926505
3. Manfredini D, Ahlberg J, Lobbezoo F. Bruxism definition: Past, present, and future – What should a prosthodontist know? J Prosthet Dent. 2022;128(5):905-912. doi:10.1016/j.prosdent.2021.01.026. PMID 33678438
4. Manfredini D et al. Epidemiology of bruxism in adults: a systematic review. J Orofac Pain. 2013;27(2):99-110. doi:10.11607/jop.921. PMID 23630682
5. Melo G et al. Bruxism: An umbrella review of systematic reviews. J Oral Rehabil. 2019;46(7):666-690. doi:10.1111/joor.12801. PMID 30993738
6. Zieliński G, Pająk A, Wójcicki M. Global prevalence of sleep bruxism and awake bruxism... J Clin Med. 2024;13(14):4259. doi:10.3390/jcm13144259. PMID 39064299
7. Oliveira JMD et al. Prevalence of awake bruxism: a systematic review. J Dent. 2023;138:104715. doi:10.1016/j.jdent.2023.104715. PMID 37739056
8. Wetselaar P et al. Associations between tooth wear and dental sleep disorders: a narrative overview. J Oral Rehabil. 2019;46(8):765-775. doi:10.1111/joor.12807. PMID 31038764
9. Wetselaar P, Lobbezoo F. The tooth wear evaluation system (TWES). J Oral Rehabil. 2016;43(1):69-80. doi:10.1111/joor.12340. PMID 26333037
10. Beddis HP, Davies SJ. Relationships between tooth wear, bruxism and temporomandibular disorders. Br Dent J. 2023;234(6):422-426. doi:10.1038/s41415-023-5584-4. PMID 36964364

Solo se leyeron los resúmenes (abstracts), no los textos completos.

## Cómo se construye el .docx
- `plantilla/docx_desempaquetado/` es el docx ya editado (XML de Word). Se edita el XML y se vuelve a comprimir:
  `cd plantilla/docx_desempaquetado && zip -r -X ../../entregables/salida.docx '[Content_Types].xml' _rels docProps word customXml`
- `scripts/make3.py` muestra cómo se aplicó el diseño tipo artículo (Times New Roman 11 pt, títulos en negro, encabezado corrido, portada sin encabezado) y cómo se insertan los logos como SVG con respaldo PNG. Está escrito para correr sobre una copia del docx anterior al diseño; el docx actual ya trae esos cambios, así que no lo vuelvas a correr sobre él.
- Verificar visualmente: `soffice --headless --convert-to pdf archivo.docx` y revisar las páginas.

## Logos
- `logos/Logo_UJAT_vector_BN.svg` y `logos/Logo_DACS_vector_BN.svg`: vectorizados en blanco y negro.
- Para vectorizar otro logo: `pip install potracer pillow numpy` y luego `python3 scripts/vectorizar_logo.py entrada.png salida.svg`.

## Skills que la usuaria quiere usar
```
npx skills add https://github.com/imbad0202/academic-research-skills --skill academic-paper
npx skills add https://github.com/imbad0202/academic-research-skills --skill academic-paper-reviewer
npx skills add https://github.com/tuminha/dental-ai-skills --skill dental-paper-fetch
npx skills add https://github.com/firecrawl/firecrawl-workflows --skill firecrawl-research-papers   # requiere FIRECRAWL_API_KEY
# dental-treatment-plan-presenter (skills.volces.com) no se pudo descargar en la sesión anterior
```
