import re, shutil, os, subprocess
from xml.sax.saxutils import escape
SRC='src/x'; OUT='build/x'
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC,OUT)
p=OUT+'/word/document.xml'
d=open(p,encoding='utf8').read()
i0=d.index('<w:body>')+8
i1=d.index('<w:sectPr')
head,body,tail=d[:i0],d[i0:i1],d[i1:]
paras=re.findall(r'<w:p[ >].*?</w:p>|<w:tbl>.*?</w:tbl>',body,flags=re.S)
# locate table
def txt(x): return ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',x))
BODY='<w:pPr><w:spacing w:line="360" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr>'
def para(t): return '<w:p>'+BODY+'<w:r><w:t xml:space="preserve">'+escape(t)+'</w:t></w:r></w:p>'
def blank(): return '<w:p>'+BODY+'</w:p>'
def h1(t): return '<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>'+escape(t)+'</w:t></w:r></w:p>'
REF='<w:pPr><w:spacing w:line="360" w:lineRule="auto"/><w:ind w:left="283" w:hanging="283"/><w:jc w:val="left"/></w:pPr>'
def ref(t): return '<w:p>'+REF+'<w:r><w:t xml:space="preserve">'+escape(t)+'</w:t></w:r></w:p>'

resumen=("El bruxismo se define como una actividad repetitiva de los músculos masticatorios, caracterizada por el apretamiento o el rechinamiento de los dientes y/o por la fijación (bracing) o el empuje (thrusting) de la mandíbula, y puede presentarse durante el sueño o durante la vigilia. De acuerdo con el consenso internacional de 2018, en personas por lo demás sanas el bruxismo no debe considerarse un trastorno, sino una conducta que puede ser un factor de riesgo (o protector) para ciertas consecuencias clínicas. Su prevalencia varía según la población estudiada y el método de evaluación: una revisión paraguas reportó 22 %–30 % para el bruxismo despierto y 1 %–15 % para el bruxismo del sueño en adultos. Entre las consecuencias clínicas estudiadas se encuentra el desgaste dental, que en una revisión narrativa se describió asociado con el bruxismo del sueño; sin embargo, una revisión sistemática sobre el bruxismo del sueño diagnosticado por polisomnografía no encontró una relación clara con consecuencias clínicas, lo que refleja la heterogeneidad de la evidencia. Asimismo, el consenso de 2018 desaconseja el uso de puntos de corte estándar y propone evaluar la actividad muscular masticatoria como un continuo, por lo que calificar un caso como «severo» requiere precisar los criterios y los métodos de evaluación empleados. El presente reporte se centra en el bruxismo severo como condición clínica: expone su definición, evaluación, epidemiología y consecuencias asociadas, y servirá de marco para la presentación del caso. Los datos del paciente y el desarrollo del tratamiento se incorporarán posteriormente.")
kw="Palabras clave: bruxismo; bruxismo del sueño; bruxismo despierto; desgaste dental; rehabilitación oral."

intro=[
"El bruxismo fue definido por consenso internacional en 2013 como una actividad repetitiva de los músculos de la mandíbula, caracterizada por el apretamiento o el rechinamiento de los dientes y/o por la fijación o el empuje de la mandíbula, con dos manifestaciones circadianas: durante el sueño (bruxismo del sueño) o durante la vigilia (bruxismo despierto). Para su operacionalización, ese consenso propuso un sistema de graduación diagnóstica en las categorías «posible», «probable» y «definitivo» [1]. En 2018 se actualizó el consenso: el bruxismo del sueño y el bruxismo despierto se definieron como actividades de los músculos masticatorios que ocurren durante el sueño (de carácter rítmico o no rítmico) y durante la vigilia (caracterizadas por contacto dentario repetitivo o sostenido y/o por fijación o empuje de la mandíbula), respectivamente. Se concluyó que, en individuos por lo demás sanos, el bruxismo no debe considerarse un trastorno, sino una conducta que puede ser un factor de riesgo (y/o protector) para ciertas consecuencias clínicas; que puede evaluarse mediante enfoques no instrumentales (principalmente el autorreporte) e instrumentales (principalmente la electromiografía); y que no deben utilizarse puntos de corte estándar para establecer su presencia o ausencia, sino valorar la actividad muscular masticatoria dentro de un continuo [2]. Esta evolución conceptual ha sido descrita como un cambio del constructo de patología a actividad motora, con posible relevancia incluso fisiológica o protectora, y se ha invitado a los profesionales de la odontología restauradora y la prostodoncia a considerarla [3].",
"La frecuencia del bruxismo varía de forma importante entre estudios. Una revisión sistemática sobre su epidemiología en adultos incluyó 35 publicaciones y extrajo datos de prevalencia solo de siete, por limitaciones metodológicas; reportó prevalencias de 22.1 % a 31 % para el bruxismo despierto y de 12.8 % ± 3.1 % para el bruxismo del sueño «frecuente», sin relación con el sexo y con una disminución en personas de edad avanzada, e hizo notar que los hallazgos deben interpretarse con cautela por depender del autorreporte [4]. Una revisión paraguas de 41 revisiones sistemáticas describió, en adultos, una prevalencia de 22 %–30 % para el bruxismo despierto y de 1 %–15 % para el bruxismo del sueño [5]. Un metaanálisis posterior estimó una prevalencia global de bruxismo de 22.22 %, con 21 % para el bruxismo del sueño y 23 % para el despierto, y de 43 % para el bruxismo del sueño cuando se evaluó mediante polisomnografía [6]. Otra revisión sistemática estableció para el bruxismo despierto «posible» una prevalencia de 16 % a 32 % y señaló que solo quince estudios alcanzaron una calidad metodológica completa [7].",
"Respecto a los factores asociados y las consecuencias clínicas, la revisión paraguas identificó como factores consistentemente asociados al bruxismo el consumo de alcohol, cafeína y tabaco, algunos medicamentos psicotrópicos, la acidificación esofágica y el humo de tabaco ajeno; una asociación plausible con signos y síntomas de trastornos temporomandibulares; y la posibilidad de complicaciones biomecánicas en implantes dentales, con evidencia no concluyente para otras restauraciones y para el impacto periodontal. Sus autores señalaron que la evidencia sobre factores asociados y efectos en las estructuras estomatognáticas fue heterogénea e inconsistente [5]. En relación con el desgaste dental, una revisión narrativa concluyó que el bruxismo del sueño se asocia con el desgaste dental, que este a su vez se asocia con dolor orofacial, sequedad bucal y enfermedad por reflujo gastroesofágico, y que dichas condiciones están interrelacionadas, lo que dificulta distinguir las consecuencias de cada una; los propios autores indicaron que se requiere más investigación para confirmar estas asociaciones [8]. Por su parte, la revisión sistemática dirigida a prostodoncistas no halló una relación clara entre el bruxismo del sueño diagnosticado por polisomnografía y consecuencias clínicas como el dolor por trastorno temporomandibular, el desgaste dental o las complicaciones en implantes, al ser los resultados de los estudios contradictorios [3].",
"El desgaste dental es una condición multifactorial que se divide en desgaste mecánico (atrición y abrasión) y desgaste químico (erosión). El sistema de evaluación del desgaste dental (Tooth Wear Evaluation System, TWES) es una guía clínica modular que permite reconocer el problema, graduar su severidad, diagnosticar sus posibles causas y monitorizar su progresión [9]. Además, al valorar y manejar un caso de desgaste dental, los dientes no deben considerarse de manera aislada, sino como parte del sistema articulatorio, integrado por los dientes, las articulaciones temporomandibulares y los músculos masticatorios; la presencia o ausencia de bruxismo y de trastornos temporomandibulares es relevante, aunque puede no existir una relación causal entre ellos, y su consideración debe formar parte de la educación del paciente y del consentimiento informado [10]. En conjunto, dado que no existen puntos de corte estándar para el bruxismo [2], el término «bruxismo severo» exige que, en cada caso, se especifiquen el método de evaluación del bruxismo y los criterios con los que se valoró su gravedad y sus consecuencias.",
]
obj="Presentar el marco conceptual y la evidencia científica actual sobre el bruxismo severo —definición, evaluación, epidemiología y consecuencias clínicas asociadas— como base para el reporte de un caso clínico."
refs=[
"1. Lobbezoo F, Ahlberg J, Glaros AG, Kato T, Koyano K, Lavigne GJ, et al. Bruxism defined and graded: an international consensus. J Oral Rehabil. 2013;40(1):2-4. doi:10.1111/joor.12011.",
"2. Lobbezoo F, Ahlberg J, Raphael KG, Wetselaar P, Glaros AG, Kato T, et al. International consensus on the assessment of bruxism: Report of a work in progress. J Oral Rehabil. 2018;45(11):837-844. doi:10.1111/joor.12663.",
"3. Manfredini D, Ahlberg J, Lobbezoo F. Bruxism definition: Past, present, and future – What should a prosthodontist know? J Prosthet Dent. 2022;128(5):905-912. doi:10.1016/j.prosdent.2021.01.026.",
"4. Manfredini D, Winocur E, Guarda-Nardini L, Paesani D, Lobbezoo F. Epidemiology of bruxism in adults: a systematic review of the literature. J Orofac Pain. 2013;27(2):99-110. doi:10.11607/jop.921.",
"5. Melo G, Duarte J, Pauletto P, Porporatti AL, Stuginski-Barbosa J, Winocur E, et al. Bruxism: An umbrella review of systematic reviews. J Oral Rehabil. 2019;46(7):666-690. doi:10.1111/joor.12801.",
"6. Zieliński G, Pająk A, Wójcicki M. Global prevalence of sleep bruxism and awake bruxism in pediatric and adult populations: a systematic review and meta-analysis. J Clin Med. 2024;13(14):4259. doi:10.3390/jcm13144259.",
"7. Oliveira JMD, Pauletto P, Massignan C, D'Souza N, Gonçalves DAG, Flores-Mir C, et al. Prevalence of awake bruxism: a systematic review. J Dent. 2023;138:104715. doi:10.1016/j.jdent.2023.104715.",
"8. Wetselaar P, Manfredini D, Ahlberg J, Johansson A, Aarab G, Papagianni CE, et al. Associations between tooth wear and dental sleep disorders: a narrative overview. J Oral Rehabil. 2019;46(8):765-775. doi:10.1111/joor.12807.",
"9. Wetselaar P, Lobbezoo F. The tooth wear evaluation system: a modular clinical guideline for the diagnosis and management planning of worn dentitions. J Oral Rehabil. 2016;43(1):69-80. doi:10.1111/joor.12340.",
"10. Beddis HP, Davies SJ. Relationships between tooth wear, bruxism and temporomandibular disorders. Br Dent J. 2023;234(6):422-426. doi:10.1038/s41415-023-5584-4.",
]

k=body.index('<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>RESUMEN')
pre=body[:k]
pre=pre.replace('REHABILITACIÓN PROTÉSICA TOTAL BIMAXILAR EN UNA PACIENTE ADULTA MAYOR: REPORTE DE CASO CLÍNICO','BRUXISMO SEVERO: REPORTE DE CASO CLÍNICO')
assert 'BRUXISMO SEVERO' in pre
new=h1('RESUMEN')+para(resumen)+para(kw)+h1('INTRODUCCIÓN')+''.join(para(t) for t in intro)+h1('OBJETIVO')+para(obj)
for s in ['PRESENTACIÓN DEL CASO CLÍNICO','MATERIAL Y MÉTODO','DESARROLLO DEL TRATAMIENTO','RESULTADOS','DISCUSIÓN','CONCLUSIÓN']:
    new+=h1(s)+blank()*4
new+=h1('REFERENCIAS BIBLIOGRÁFICAS')+''.join(ref(r) for r in refs)
open(p,'w',encoding='utf8').write(head+pre+new+tail)
f=OUT+'/word/footer1.xml'
t=open(f,encoding='utf8').read()
assert 'prótesis total bimaxilar' in t
open(f,'w',encoding='utf8').write(t.replace('Caso clínico de prótesis total bimaxilar','Caso clínico de bruxismo severo'))
# core props title
c=OUT+'/docProps/core.xml'
t=open(c,encoding='utf8').read().replace('<dc:title/>','<dc:title>Bruxismo severo: reporte de caso clínico</dc:title>').replace('python-docx','Diego Esteban Castro Hernández').replace('generated by Diego Esteban Castro Hernández','')
open(c,'w',encoding='utf8').write(t)
os.makedirs('/home/claude/out',exist_ok=True)
dst='/home/claude/out/Resumen_caso_clinico_bruxismo_severo.docx'
if os.path.exists(dst): os.remove(dst)
subprocess.run(['zip','-q','-r','-X',os.path.abspath(dst),'[Content_Types].xml','_rels','docProps','word','customXml'],cwd=OUT,check=True)
print('ok',dst)
