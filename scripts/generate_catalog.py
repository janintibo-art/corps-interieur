"""Generate original French starter catalogue and a deliberately schematic geometry."""
import json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
parts=[]
BASE="https://openstax.org/books/anatomy-and-physiology-2e/pages/"
S="7-chapter-review"; A="8-chapter-review"; O="1-2-structural-organization-of-the-human-body"
def ell(c,s): return {"type":"ellipsoid","center":c,"size":s}
def seg(a,b,r): return {"type":"segment","a":a,"b":b,"radius":r}
def part(id,name,system,region,loc,func,detail,shapes=(),source=O,sex="both",clinical=""):
    parts.append(dict(id=id,name=name,system=system,region=region,location=loc,function=func,structure=detail,clinical=clinical,shapes=list(shapes),source=BASE+source,sex=sex))
def bone(id,name,region,loc,func,detail,shapes=(),source=S):
    part(id,name,"skeleton",region,loc,func,detail,shapes,source)
def pair(id,name,region,loc,func,detail,shape,source=A):
    for side,x in [("droit",-1),("gauche",1)]:
        bone(id+"_"+side,name+" "+("droite" if side=="droit" and id in {"clavicle","scapula","fibula","patella"} else side),region,loc+" · côté "+side,func,detail,shape(x),source)
# Head, axial
bone("frontal","Os frontal","Tête","Avant du crâne, au-dessus des orbites","Protège l'avant de l'encéphale et contribue aux orbites.","Os impair de la voûte crânienne.",[ell([0,1.685,.035],[.135,.078,.115])],"7-2-the-skull")
bone("occipital","Os occipital","Tête","Arrière et base du crâne","Encadre le passage entre crâne et canal vertébral.","Os impair comportant le foramen magnum.",[ell([0,1.63,-.067],[.13,.09,.05])],"7-2-the-skull")
for id,name,loc,fun,detail,c,sz in [
 ("parietal","Os pariétal","Voûte crânienne","Protège les régions supérieures de l'encéphale.","Os plat de la voûte.",(.045,1.73,-.015),(.09,.07,.13)),
 ("temporal","Os temporal","Flanc et base du crâne","Participe à la protection et abrite des structures auditives.","Comprend notamment des régions squameuse et pétreuse.",(.068,1.65,-.027),(.035,.065,.09)),
 ("maxilla","Maxillaire","Mâchoire supérieure","Porte les dents supérieures et participe au palais et aux orbites.","Os facial contenant le sinus maxillaire.",(.034,1.595,.05),(.067,.045,.06)),
 ("zygomatic","Os zygomatique","Pommette et bord latéral de l'orbite","Donne le relief de la joue et participe à l'orbite.","Os facial en relation avec le maxillaire et le temporal.",(.057,1.625,.058),(.036,.038,.045)),
 ("nasal","Os nasal","Racine du nez","Soutient la partie osseuse du nez.","Petit os facial pair.",(.012,1.625,.083),(.021,.039,.022)),
 ("lacrimal","Os lacrymal","Paroi médiale de l'orbite","Participe à la région de drainage des larmes.","Petit os fin de l'orbite.",(.021,1.635,.069),(.011,.026,.015)),
 ("palatine","Os palatin","Arrière du palais dur","Contribue au palais et à la cavité nasale.","Os facial pair.",(.022,1.58,.018),(.034,.009,.039)),
 ("concha","Cornet nasal inférieur","Paroi latérale de la cavité nasale","Contribue à conditionner l'air inspiré.","Os facial indépendant des cornets de l'ethmoïde.",(.014,1.607,.038),(.012,.017,.036)),
 ("malleus","Marteau","Oreille moyenne","Transmet les vibrations du tympan à l'enclume.","Petit osselet.",(.07,1.647,-.022),(.006,.01,.006)),
 ("incus","Enclume","Oreille moyenne","Transmet les vibrations du marteau à l'étrier.","Osselet de l'oreille moyenne.",(.07,1.636,-.022),(.007,.009,.006)),
 ("stapes","Étrier","Oreille moyenne","Transmet les vibrations à la fenêtre ovale.","Très petit osselet.",(.065,1.63,-.022),(.005,.007,.005)),
]:
    pair(id,name,"Tête",loc,fun,detail,lambda x,c=c,sz=sz:[ell([x*c[0],c[1],c[2]],sz)],"7-2-the-skull")
bone("sphenoid","Os sphénoïde","Tête","Base du crâne","Relie plusieurs os du crâne et participe aux orbites.","Os irrégulier portant la selle turcique.",[ell([0,1.635,0],[.10,.035,.075])],"7-2-the-skull")
bone("ethmoid","Os ethmoïde","Tête","Entre les orbites, au-dessus du nez","Participe à la cavité nasale et au passage des fibres olfactives.","Os léger avec lame criblée.",[ell([0,1.65,.029],[.03,.026,.048])],"7-2-the-skull")
bone("vomer","Vomer","Tête","Cloison nasale inférieure","Sépare en partie les fosses nasales.","Os impair mince.",[ell([0,1.603,.045],[.007,.03,.044])],"7-2-the-skull")
bone("mandible","Mandibule","Tête","Mâchoire inférieure","Permet la mastication en s'articulant aux temporaux.","Corps et deux branches montantes.",[seg([-.05,1.56,.024],[0,1.557,.067],.014),seg([0,1.557,.067],[.05,1.56,.024],.014),seg([-.05,1.56,.024],[-.057,1.605,.005],.012),seg([.05,1.56,.024],[.057,1.605,.005],.012)],"7-2-the-skull")
bone("hyoid","Os hyoïde","Cou","Partie antérieure du cou","Sert d'ancrage à des muscles de la langue et du larynx.","Os en forme de U, sans articulation osseuse directe.",[ell([0,1.515,.037],[.035,.010,.022])])
for group,n,top,step,reg,fun in [
 ("C",7,1.53,.014,"Cou","Soutient la tête et protège la moelle cervicale."),
 ("T",12,1.425,.023,"Thorax","S'articule avec les côtes et protège la moelle thoracique."),
 ("L",5,1.145,.035,"Abdomen","Supporte les charges du tronc et protège les structures nerveuses lombaires.")
]:
    for k in range(1,n+1):
        extra={"C1":"Atlas : soutient le crâne.","C2":"Axis : porte la dent autour de laquelle tourne l'atlas."}.get(group+str(k),"Corps vertébral, arc et processus ; la forme varie selon l'étage.")
        bone(group.lower()+str(k),"Vertèbre "+group+str(k),reg,"Rachis "+{"C":"cervical","T":"thoracique","L":"lombaire"}[group],fun,extra,[ell([0,top-step*(k-1),-.052],[.036 if group=="C" else .049,step*.79,.04])],"7-3-the-vertebral-column")
bone("sacrum","Sacrum","Bassin","Arrière du bassin","Transmet le poids du rachis au bassin.","Résulte de la fusion des vertèbres sacrées.",[ell([0,.965,-.058],[.09,.12,.038])])
bone("coccyx","Coccyx","Bassin","Sous le sacrum","Point d'attache des tissus du plancher pelvien.","Petit os terminal du rachis.",[ell([0,.885,-.044],[.025,.045,.021])])
bone("sternum","Sternum","Thorax","Milieu antérieur du thorax","Participe à la cage thoracique.","Manubrium, corps et processus xiphoïde.",[ell([0,1.315,.096],[.035,.18,.018])],"7-4-the-thoracic-cage")
for i in range(1,13):
    for s,x in [("droite",-1),("gauche",1)]:
        y=1.44-(i-1)*.025; w=.08+.007*min(i,6)-.006*max(0,i-8); d=.083
        coords=[[x*w*math.sin(math.pi*j/10),y-.022*math.sin(math.pi*j/10),-.052+d*(1-math.cos(math.pi*j/10))] for j in range(1,10 if i<=10 else 7)]
        bone(f"rib_{i}_{s}",f"Côte {i} {s}","Thorax","Côté "+s+" de la cage thoracique","Contribue à protéger les organes thoraciques et aux mouvements respiratoires.",("Vraie côte : cartilage relié au sternum." if i<=7 else "Fausse côte : liaison indirecte au sternum." if i<=10 else "Côte flottante : pas d'attache antérieure au sternum."),[seg(a,b,.006) for a,b in zip(coords,coords[1:])],"7-4-the-thoracic-cage")
# Appendicular
for id,name,reg,loc,fun,detail,a,b,r in [
 ("clavicle","Clavicule","Épaule","Entre sternum et épaule","Relie la ceinture scapulaire au tronc.","Os long incurvé.",(.018,1.458,.065),(.17,1.455,.01),.01),
 ("scapula","Scapula","Épaule","Arrière de l'épaule","Participe à l'articulation de l'épaule.","Os plat avec glène, épine et acromion.",(.085,1.43,-.068),(.155,1.33,-.069),.027),
 ("humerus","Humérus","Bras","Entre épaule et coude","Levier des mouvements de l'épaule et du coude.","Tête proximale, diaphyse et condyles distaux.",(.175,1.43,0),(.245,1.165,0),.018),
 ("radius","Radius","Avant-bras","Côté du pouce","Participe à la rotation de l'avant-bras et au poignet.","Tête proximale, corps et extrémité distale.",(.26,1.16,.009),(.315,.93,.018),.012),
 ("ulna","Ulna","Avant-bras","Côté du petit doigt","Participe à la charnière du coude.","Olécrâne, corps et tête distale.",(.235,1.16,-.006),(.289,.932,-.003),.011),
 ("femur","Fémur","Cuisse","Entre hanche et genou","Transmet les charges et sert de levier à la marche.","Tête, col, diaphyse, trochanters et condyles.",(.10,.885,0),(.115,.488,0),.026),
 ("tibia","Tibia","Jambe","Partie médiale de la jambe","Principal os porteur de la jambe.","Plateau tibial, corps et malléole médiale.",(.10,.48,0),(.103,.108,0),.02),
 ("fibula","Fibula","Jambe","Partie latérale de la jambe","Contribue à la stabilité de la cheville et aux attaches musculaires.","Tête, corps et malléole latérale.",(.138,.47,-.006),(.139,.10,-.005),.011),
]:
    pair(id,name,reg,loc,fun,detail,lambda x,a=a,b=b,r=r:[seg([x*a[0],*a[1:]],[x*b[0],*b[1:]],r)])
pair("pelvis","Os coxal","Bassin","Côté du bassin","Relie la colonne et les membres inférieurs.","Fusion de l'ilion, de l'ischion et du pubis.",lambda x:[ell([x*.073,.94,-.012],[.12,.15,.092]),seg([x*.08,.92,0],[x*.018,.875,.048],.018)])
pair("patella","Patella","Genou","Devant l'articulation du genou","Améliore le bras de levier du quadriceps.","Os sésamoïde enchâssé dans l'appareil extenseur.",lambda x:[ell([x*.115,.487,.025],[.046,.048,.024])])
carps=["Scaphoïde","Lunatum","Triquétrum","Pisiforme","Trapèze","Trapézoïde","Capitatum","Hamatum"]
tars=["Talus","Calcanéus","Naviculaire","Cuboïde","Cunéiforme médial","Cunéiforme intermédiaire","Cunéiforme latéral"]
for side,x in [("droit",-1),("gauche",1)]:
    for i,name in enumerate(carps):
        bone(f"carp_{side}_{i}",f"{name} du carpe {side}","Main","Région du poignet, côté "+side,"Contribue aux articulations et à la stabilité du poignet.","Petit os du carpe, disposé parmi deux rangées d'os.",[ell([x*(.279+(i%4)*.014),.929-(i//4)*.015,.009],[.013,.014,.017])],A)
    for i,name in enumerate(tars):
        bone(f"tars_{side}_{i}",f"{name} {side}","Pied","Arrière ou milieu du pied, côté "+side,"Participe au transfert de charge et à la mobilité du pied.","Os du tarse ; sa forme et ses articulations dépendent de sa position.",[ell([x*(.084+(i%3)*.022),.059,.010+(i//3)*.036],[.022,.035,.034])],A)
    for digit in range(1,6):
        xx=.278+(digit-1)*.014
        bone(f"meta_hand_{side}_{digit}",f"Métacarpien {digit} {side}","Main","Paume, rayon "+str(digit)+" du côté "+side,"Soutient la paume et transmet les forces entre poignet et doigts.","Os long avec base, corps et tête.",[seg([x*xx,.9,.009],[x*(xx+.003),.85,.012],.006)],A)
        fx=.079+(digit-1)*.018
        bone(f"meta_foot_{side}_{digit}",f"Métatarsien {digit} {side}","Pied","Avant-pied, rayon "+str(digit)+" du côté "+side,"Transmet les charges et contribue aux arches du pied.","Os long avec base, corps et tête.",[seg([x*fx,.047,.067],[x*fx,.039,.118],.008)],A)
        for limb,reg,start,step in [("hand","Main",.85,.026),("foot","Pied",.118,.021)]:
            stages=["proximale","distale"] if digit==1 else ["proximale","moyenne","distale"]
            for j,stage in enumerate(stages):
                shapes=[seg([x*(xx+.003),start-step*j,.012],[x*(xx+.003),start-step*(j+1)+.003,.012],.005)] if limb=="hand" else [seg([x*fx,.035,start+step*j],[x*fx,.035,start+step*(j+1)-.003],.007)]
                bone(f"ph_{limb}_{side}_{digit}_{j}",f"Phalange {stage} du {'doigt' if limb=='hand' else 'doigt de pied'} {digit} {side}",reg,f"Rayon {digit}, côté {side}","Permet le mouvement segmentaire du doigt ou de l'orteil.","Petit os long articulé avec les segments voisins.",shapes,A)
assert sum(p["system"]=="skeleton" for p in parts)==206, len(parts)
# Skin and muscles: teaching geometry
skin=[ell([0,1.66,0],[.166,.218,.178]),ell([0,1.495,0],[.09,.125,.095]),ell([0,1.29,0],[.32,.37,.22]),ell([0,1.03,0],[.25,.25,.18]),ell([0,.93,0],[.29,.17,.19])]
for x in [-1,1]:
    skin += [seg([x*.15,1.44,0],[x*.245,1.16,0],.052),seg([x*.245,1.16,0],[x*.302,.93,0],.04),ell([x*.307,.85,.009],[.089,.17,.055]),seg([x*.092,.90,0],[x*.113,.49,0],.077),seg([x*.113,.49,0],[x*.118,.11,0],.045),ell([x*.118,.055,.069],[.10,.088,.22])]
part("skin","Peau","skin","Ensemble du corps","Enveloppe externe","Barrière protectrice, rôle sensoriel et thermorégulation.","Épiderme et derme ; le tissu sous-cutané se trouve en profondeur.",skin,"5-chapter-review")
for id,name,loc,fun,a,b,r in [
 ("deltoid","Deltoïde","Épaule","Élévation et stabilisation du bras.",(.15,1.45,0),(.192,1.35,0),.05),
 ("biceps","Biceps brachial","Avant du bras","Flexion du coude et supination.",(.172,1.37,.028),(.238,1.18,.03),.033),
 ("triceps","Triceps brachial","Arrière du bras","Extension du coude.",(.172,1.38,-.035),(.24,1.18,-.026),.032),
 ("pectoralis","Grand pectoral","Avant du thorax","Rapproche le bras du tronc et participe à sa rotation.",(.026,1.416,.079),(.145,1.38,.056),.06),
 ("rectus","Droit de l'abdomen","Avant de l'abdomen","Flexion du tronc et stabilisation du bassin.",(.042,1.27,.079),(.042,1.045,.077),.033),
 ("quadriceps","Quadriceps fémoral","Avant de la cuisse","Extension du genou.",(.09,.85,.039),(.12,.535,.035),.053),
 ("hamstrings","Ischio-jambiers","Arrière de la cuisse","Flexion du genou et participation à l'extension de hanche.",(.09,.85,-.04),(.12,.535,-.03),.045),
 ("gastrocnemius","Gastrocnémien","Mollet","Participe à la flexion plantaire et à la flexion du genou.",(.113,.455,-.019),(.12,.26,-.026),.043),
 ("latissimus","Grand dorsal","Dos","Extension et adduction du bras.",(.126,1.38,-.069),(.035,1.11,-.079),.05),
 ("gluteus","Grand glutéal","Fesse","Extension de la hanche.",(.088,.975,-.058),(.10,.858,-.051),.058)
]:
    for side,x in [("droit",-1),("gauche",1)]:
        part(id+"_"+side,name+" "+side,"muscles",loc,loc+" du côté "+side,fun,"Muscle squelettique strié, commandé par les nerfs moteurs et relié aux os par ses insertions.",[seg([x*a[0],*a[1:]],[x*b[0],*b[1:]],r)],"11-chapter-review")
def organ(id,name,sys,reg,loc,fun,detail,c,sz,source=O,sex="both",extra=()):
    part(id,name,sys,reg,loc,fun,detail,[ell(c,sz),*extra],source,sex)
organ("brain","Encéphale","nervous","Tête","Cavité crânienne","Intègre les informations sensorielles et coordonne les fonctions nerveuses.","Hémisphères cérébraux, cervelet et tronc cérébral.",[0,1.676,-.004],[.133,.128,.139],"13-chapter-review")
part("spinal","Moelle épinière","nervous","Rachis","Canal vertébral","Transmet les signaux et participe aux réflexes.","Tissu nerveux central protégé par des méninges.",[seg([0,1.51,-.04],[0,1.12,-.04],.012)],"13-chapter-review")
organ("heart","Cœur","cardio","Thorax","Médiastin, entre les poumons","Propulse le sang vers les poumons et les autres tissus.","Quatre cavités : deux atriums et deux ventricules ; valves entre cavités et gros vaisseaux.",[.023,1.31,.045],[.107,.145,.096],"19-chapter-review")
part("aorta","Aorte","cardio","Thorax / abdomen","Depuis le ventricule gauche","Distribue le sang de la circulation systémique.","Grande artère élastique : portion ascendante, crosse et portion descendante.",[seg([.027,1.36,.018],[.027,1.44,.02],.015),seg([.027,1.44,.02],[-.015,1.43,-.018],.015),seg([-.015,1.43,-.018],[-.015,.99,-.015],.013)],"20-chapter-review")
part("vena_cava","Veine cave inférieure","cardio","Abdomen","À droite de l'aorte","Ramène le sang de la partie inférieure du corps au cœur.","Grande veine systémique.",[seg([-.03,.96,-.01],[-.03,1.31,-.01],.015)],"20-chapter-review")
for side,x,lobes in [("droit",-1,"trois lobes"),("gauche",1,"deux lobes")]:
    organ("lung_"+side,"Poumon "+side,"respiratory","Thorax","Cavité thoracique, côté "+side,"Assure les échanges d'oxygène et de dioxyde de carbone.","Bronches, bronchioles et alvéoles ; "+lobes+".",[x*.085,1.335,-.002],[.117,.237,.136],"22-chapter-review")
part("trachea","Trachée","respiratory","Cou / thorax","Entre larynx et bronches","Conduit l'air vers les bronches.","Tube maintenu ouvert par des cartilages.",[seg([0,1.525,.022],[0,1.395,.015],.015)],"22-chapter-review")
organ("liver","Foie","digestive","Abdomen","Partie supérieure droite de l'abdomen","Métabolise des nutriments, produit la bile et transforme de nombreuses substances.","Organe glandulaire parcouru de vaisseaux et de voies biliaires.",[-.065,1.163,.041],[.205,.122,.128],"23-chapter-review")
organ("stomach","Estomac","digestive","Abdomen","Partie supérieure gauche de l'abdomen","Brasse les aliments et amorce leur digestion chimique.","Sac musculaire comprenant notamment fundus, corps et région pylorique.",[.074,1.127,.059],[.124,.142,.093],"23-chapter-review")
organ("pancreas","Pancréas","digestive","Abdomen","En profondeur derrière l'estomac","Sécrète des enzymes digestives et des hormones régulant la glycémie.","Glande allongée à fonctions exocrine et endocrine.",[.01,1.089,-.005],[.15,.036,.047],"23-chapter-review")
organ("gallbladder","Vésicule biliaire","digestive","Abdomen","Face inférieure du foie","Stocke et concentre la bile.", "Petit réservoir relié aux voies biliaires.",[-.055,1.103,.076],[.025,.051,.028],"23-chapter-review")
part("small_intestine","Intestin grêle","digestive","Abdomen","Entre l'estomac et le gros intestin","Assure l'essentiel de l'absorption des nutriments.","Duodénum, jéjunum et iléon ; paroi avec villosités.",[seg([-.06 if i%2==0 else .06,1.053-i*.017,.055],[.06 if i%2==0 else -.06,1.043-i*.017,.055],.017) for i in range(6)],"23-chapter-review")
part("colon","Gros intestin","digestive","Abdomen","Autour de l'intestin grêle","Absorbe notamment eau et électrolytes et forme les selles.","Cæcum, côlon ascendant, transverse, descendant et sigmoïde, puis rectum.",[seg([-.095,.934,.025],[-.095,1.062,.025],.019),seg([-.095,1.062,.025],[.091,1.062,.025],.019),seg([.091,1.062,.025],[.091,.94,.025],.019),seg([.091,.94,.025],[0,.91,.03],.019)],"23-chapter-review")
for side,x in [("droit",-1),("gauche",1)]:
    organ("kidney_"+side,"Rein "+side,"urinary","Abdomen","Région lombaire, en arrière, côté "+side,"Filtre le plasma et régule l'équilibre hydrique et électrolytique.","Cortex, médulla et système collecteur ; unité fonctionnelle : néphron.",[x*.071,1.115,-.048],[.063,.104,.052],"25-chapter-review")
    part("ureter_"+side,"Uretère "+side,"urinary","Abdomen / bassin","Entre rein et vessie, côté "+side,"Transporte l'urine vers la vessie.","Conduit musculaire à péristaltisme.",[seg([x*.064,1.078,-.041],[x*.024,.91,.01],.006)],"25-chapter-review")
organ("bladder","Vessie","urinary","Bassin","Partie antérieure du petit bassin","Stocke l'urine avant son évacuation.","Organe creux à paroi musculaire distensible.",[0,.91,.045],[.074,.07,.066],"25-chapter-review")
organ("spleen","Rate","lymphatic","Abdomen","Partie supérieure gauche","Filtre le sang et participe aux réponses immunitaires.","Pulpe rouge et pulpe blanche.",[.105,1.174,-.026],[.046,.088,.055],"21-chapter-review")
organ("thyroid","Thyroïde","endocrine","Cou","Avant du cou, près de la trachée","Produit des hormones impliquées dans la régulation du métabolisme.","Deux lobes réunis par un isthme.",[0,1.489,.043],[.07,.043,.037],"17-chapter-review")
organ("uterus","Utérus","reproductive","Bassin","Entre la vessie et le rectum","Organe musculaire où peut se développer une grossesse.","Fond, corps, col ; parois comportant un endomètre et un myomètre.",[0,.929,-.015],[.075,.082,.057],"27-chapter-review","female")
for side,x in [("droit",-1),("gauche",1)]:
    organ("ovary_"+side,"Ovaire "+side,"reproductive","Bassin","Côté "+side+" de l'utérus","Produit des ovocytes et des hormones.","Gonade contenant des follicules à différents stades.",[x*.067,.94,-.017],[.038,.023,.024],"27-chapter-review","female")
    organ("testis_"+side,"Testicule "+side,"reproductive","Bassin","Dans le scrotum, côté "+side,"Produit des spermatozoïdes et de la testostérone.","Gonade contenant notamment des tubes séminifères.",[x*.023,.82,.039],[.04,.05,.035],"27-chapter-review","male")
organ("prostate","Prostate","reproductive","Bassin","Sous la vessie, autour de l'urètre proximal","Contribue au liquide séminal.","Glande de l'appareil reproducteur masculin.",[0,.862,.024],[.045,.04,.04],"27-chapter-review","male")
# Additional individual structures V4 (schematic fallback for female).
part("esophagus","Œsophage","digestive","Thorax / cou","Arrière de la trachée, depuis le pharynx jusqu'à l'estomac","Achemine les aliments et les liquides vers l'estomac grâce à des contractions coordonnées.","Tube musculaire traversant le médiastin et le diaphragme.",[seg([0,1.49,-.015],[.01,1.18,-.014],.014)],"23-3-the-mouth-pharynx-and-esophagus")
organ("appendix","Appendice vermiforme","digestive","Abdomen","Prolongement du cæcum, habituellement dans la partie inférieure droite de l'abdomen","Contient du tissu lymphoïde et participe à l'immunité intestinale.","Petit tube borgne dont la position varie selon les individus.",[-.089,.92,.035],[.015,.042,.016],"23-5-the-small-and-large-intestines")
organ("rectum_organ","Rectum","digestive","Bassin","Entre le côlon sigmoïde et le canal anal, en arrière des voies urinaires","Accumule temporairement les selles avant leur évacuation.","Segment terminal du gros intestin à paroi musculaire.",[0,.87,-.044],[.042,.125,.043],"23-5-the-small-and-large-intestines")
for side,x in [("droit",-1),("gauche",1)]:
    organ("adrenal_"+side,"Glande surrénale "+("droite" if side=="droit" else "gauche"),"endocrine","Abdomen","Au-dessus du rein, côté "+side,"Produit des hormones participant notamment au métabolisme et aux réponses au stress.","Cortex périphérique et médulla centrale.",[x*.071,1.178,-.048],[.04,.028,.036],"17-6-the-adrenal-glands")
# Original introductory expansions; a medical reviewer must validate the finished atlas.
expansions={
"heart": ("19-1-heart-anatomy", "Architecture : les atriums reçoivent le sang et les ventricules l'éjectent. Les valves tricuspide et mitrale séparent atriums et ventricules ; les valves pulmonaire et aortique se situent à la sortie des ventricules. La paroi comprend l'endocarde, le myocarde et l'épicarde. Le péricarde entoure le cœur.\nCirculation : le côté droit reçoit le sang veineux systémique et l'envoie vers les poumons ; le côté gauche reçoit le sang oxygéné et le distribue à l'organisme. Les artères coronaires alimentent le myocarde.\nRelations : le cœur repose au-dessus du diaphragme, derrière le sternum, dans le médiastin."),
"liver": ("23-6-accessory-organs-in-digestion-the-liver-pancreas-and-gallbladder", "Architecture : le foie comporte des lobes et un tissu organisé en unités microscopiques traversées par des vaisseaux et des canalicules biliaires.\nCirculation : il reçoit du sang de l'artère hépatique et de la veine porte ; les veines hépatiques rejoignent la veine cave inférieure.\nFonctions : production de bile, stockage et traitement de nutriments, synthèse de protéines plasmatiques et transformation de certaines substances."),
"lung_droit": ("22-2-the-lungs","Le poumon comporte un sommet, une base reposant sur le diaphragme et des faces costale et médiastinale. Les bronches entrent avec les vaisseaux par le hile.\nSes trois lobes sont séparés par des fissures. Les voies aériennes se ramifient jusqu'aux zones alvéolaires, où les gaz diffusent entre l'air et les capillaires.\nLa plèvre viscérale recouvre le poumon ; la plèvre pariétale tapisse la paroi thoracique."),
"lung_gauche": ("22-2-the-lungs","Le poumon gauche est divisé en deux lobes et présente une incisure qui laisse de la place au cœur. Les bronches entrent avec les vaisseaux par le hile.\nLes ramifications bronchiques conduisent l'air vers les alvéoles ; leur proximité avec les capillaires permet les échanges gazeux. Les deux feuillets pleuraux facilitent les mouvements respiratoires."),
"kidney_droit": ("25-3-gross-anatomy-of-the-kidney","La capsule fibreuse entoure le rein. Le cortex est périphérique ; la médulla contient notamment les pyramides rénales. L'urine gagne les calices, puis le pelvis rénal et l'uretère.\nLes néphrons comprennent un corpuscule rénal et un système tubulaire qui modifie le filtrat.\nLe hile permet notamment le passage des vaisseaux et des voies excrétrices."),
"kidney_gauche": ("25-3-gross-anatomy-of-the-kidney","La capsule fibreuse entoure le rein. Le cortex est périphérique ; la médulla contient notamment les pyramides rénales. L'urine gagne les calices, puis le pelvis rénal et l'uretère.\nLes néphrons comprennent un corpuscule rénal et un système tubulaire qui modifie le filtrat.\nLe hile permet notamment le passage des vaisseaux et des voies excrétrices."),
"femur_droit": ("8-4-bones-of-the-lower-limb","Extrémité proximale : la tête s'articule avec l'acétabulum de l'os coxal et se prolonge par le col. Les trochanters servent d'insertions musculaires.\nDiaphyse : le corps du fémur est l'axe porteur principal de la cuisse.\nExtrémité distale : les condyles participent à l'articulation du genou avec le tibia ; la surface patellaire reçoit la patella."),
"femur_gauche": ("8-4-bones-of-the-lower-limb","Extrémité proximale : la tête s'articule avec l'acétabulum de l'os coxal et se prolonge par le col. Les trochanters servent d'insertions musculaires.\nDiaphyse : le corps du fémur est l'axe porteur principal de la cuisse.\nExtrémité distale : les condyles participent à l'articulation du genou avec le tibia ; la surface patellaire reçoit la patella.")
}
# Extended educational descriptions, checked against cited chapter references.
for side in ("droit","gauche"):
    expansions["humerus_"+side]=("8-2-bones-of-the-upper-limb","Extrémité supérieure : la tête arrondie s'articule avec la glène de la scapula. Les tubercules servent d'insertions aux muscles de l'épaule.\nCorps : comprend notamment un relief d'insertion deltoïdienne.\nExtrémité inférieure : la trochlée s'articule avec l'ulna et le capitulum avec la tête du radius.")
    expansions["radius_"+side]=("8-2-bones-of-the-upper-limb","La tête proximale du radius s'articule avec l'humérus et l'ulna. Sa tubérosité reçoit le tendon du biceps.\nLe radius est situé du côté du pouce en position anatomique ; il tourne autour de l'ulna lors de la pronation et de la supination.\nSon extrémité distale contribue à l'articulation du poignet.")
    expansions["ulna_"+side]=("8-2-bones-of-the-upper-limb","L'olécrâne forme la pointe du coude. L'incisure trochléaire accueille la trochlée de l'humérus ; l'incisure radiale participe à l'articulation radio-ulnaire proximale.\nDans la région distale, l'ulna s'articule avec le radius et participe à la stabilité de l'avant-bras.")
    expansions["tibia_"+side]=("8-4-bones-of-the-lower-limb","Le plateau tibial s'articule avec les condyles fémoraux. La tubérosité tibiale reçoit le ligament patellaire.\nLe corps du tibia est une composante majeure de l'appui pendant la marche. Son extrémité distale forme la malléole médiale et contribue à l'articulation de la cheville.")
    expansions["fibula_"+side]=("8-4-bones-of-the-lower-limb","La tête de la fibula s'articule avec le tibia au voisinage du genou. Le corps offre des surfaces d'insertions musculaires.\nL'extrémité inférieure forme la malléole latérale et aide à stabiliser la cheville. La fibula n'est pas l'os principal de transmission du poids de la jambe.")
    expansions["clavicle_"+side]=("8-1-the-pectoral-girdle","La clavicule relie le manubrium du sternum à l'acromion de la scapula. Elle possède une forme courbe et soutient la ceinture scapulaire, maintenant l'épaule à distance du thorax.\nSes deux extrémités constituent des articulations qui accompagnent les mouvements du membre supérieur.")
    expansions["pelvis_"+side]=("8-3-the-pelvic-girdle-and-pelvis","L'os coxal comprend l'ilion, l'ischion et le pubis ; ils fusionnent autour de l'acétabulum, qui reçoit la tête fémorale.\nIl s'articule en arrière avec le sacrum et en avant avec son homologue au niveau de la symphyse pubienne. Le bassin protège et soutient les viscères pelviens.")
    expansions["patella_"+side]=("8-4-bones-of-the-lower-limb","Os sésamoïde situé dans le tendon du quadriceps, la patella glisse sur la surface antérieure du fémur. La face postérieure est articulaire.\nSa position améliore l'efficacité mécanique de l'extension du genou.")
    expansions["adrenal_"+side]=("17-6-the-adrenal-glands","Le cortex comprend plusieurs zones qui produisent notamment des minéralocorticoïdes, des glucocorticoïdes et des androgènes.\nLa médulla sécrète surtout adrénaline et noradrénaline.\nCes deux régions ont des fonctions distinctes dans l'équilibre interne de l'organisme.")
expansions.update({
"sternum":("7-4-the-thoracic-cage","Le sternum est formé d'un manubrium supérieur, d'un corps et d'un processus xiphoïde inférieur. Il reçoit en haut les clavicules. Les cartilages costaux antérieurs s'y attachent directement ou indirectement selon le niveau. Il constitue la partie antérieure de la cage thoracique."),
"mandible":("7-2-the-skull","Le corps supporte les dents inférieures. Chaque branche se termine en arrière par le processus condylaire et en avant par le processus coronoïde. L'articulation temporo-mandibulaire participe aux mouvements de mastication."),
"frontal":("7-2-the-skull","L'os frontal forme le front, une partie de la voûte du crâne et le toit des orbites. Il s'unit aux pariétaux par la suture coronale."),
"occipital":("7-2-the-skull","L'os occipital forme une partie de la base et de la paroi postérieure du crâne. Le foramen magnum permet notamment le passage de la moelle allongée vers la moelle épinière. Les condyles occipitaux s'articulent avec l'atlas."),
"c1":("7-3-the-vertebral-column","L'atlas, première vertèbre cervicale, porte le crâne. Il possède des arcs antérieur et postérieur et des masses latérales. Il participe aux mouvements entre la tête et le rachis."),
"c2":("7-3-the-vertebral-column","L'axis porte un processus odontoïde, autour duquel l'atlas peut tourner. Cette disposition contribue à la rotation de la tête."),
"sacrum":("7-3-the-vertebral-column","Le sacrum est issu de la fusion de vertèbres sacrées. Sa base s'articule avec la cinquième vertèbre lombaire et ses surfaces latérales avec les os coxaux. Les foramens sacrés permettent le passage de structures nerveuses."),
"esophagus":("23-3-the-mouth-pharynx-and-esophagus","Le tube œsophagien traverse le cou et la cage thoracique puis franchit le diaphragme. Les contractions péristaltiques déplacent le bol alimentaire.\nSa muqueuse est adaptée au passage des aliments ; sa jonction inférieure avec l'estomac aide à contrôler le reflux."),
"appendix":("23-5-the-small-and-large-intestines","L'appendice s'attache au cæcum. Sa forme et son orientation sont variables. La paroi comporte des éléments du tissu lymphoïde associé à l'intestin."),
"rectum_organ":("23-5-the-small-and-large-intestines","Le rectum prolonge le côlon sigmoïde et se termine au canal anal. Il contribue au stockage des selles et à la coordination de la défécation.")
})
# V5: dedicated descriptions for each wrist/hand/foot bone, preserving stable IDs.
carpal_detail = [
 ("Scaphoïde","Rangée proximale, côté du pouce.","Sa forme allongée franchit la transition entre les deux rangées du carpe ; il participe aux articulations avec le radius et les os voisins."),
 ("Lunatum (semi-lunaire)","Rangée proximale, au centre du poignet.","Sa face proximale convexe regarde le radius. Sa concavité distale reçoit le capitatum ; il accompagne les mouvements de flexion et d'extension."),
 ("Triquétrum (pyramidal)","Rangée proximale, du côté ulnaire.","Il s'articule notamment avec le lunatum et l'hamatum. Le pisiforme s'appuie sur sa face palmaire."),
 ("Pisiforme","Face palmaire du triquétrum.","Petit os sésamoïde situé dans le tendon du fléchisseur ulnaire du carpe. Il contribue au levier de ce muscle et forme un relief palpable au bord interne du poignet."),
 ("Trapèze","Rangée distale, sous le premier métacarpien.","Son articulation en selle avec la base du premier métacarpien facilite l'opposition du pouce. Il contribue aussi à la stabilité de la colonne radiale du carpe."),
 ("Trapézoïde","Rangée distale, à la base de l'index.","Enchâssé entre le trapèze et le capitatum, il contribue à la stabilité de la base du deuxième métacarpien."),
 ("Capitatum (grand os)","Centre de la rangée distale.","Sa partie arrondie proximale s'engage entre les os de la rangée proximale. Il est notamment en rapport avec la base du troisième métacarpien."),
 ("Hamatum (os crochu)","Rangée distale, côté des quatrième et cinquième métacarpiens.","Son crochet se projette vers la paume et sert de repère pour les tissus du bord ulnaire. Il participe aux articulations des rayons de l'annulaire et du petit doigt.")
]
tarsal_detail = [
 ("Talus (astragale)","Entre la jambe et le calcanéus.","Sa trochlée s'emboîte dans la mortaise tibio-fibulaire. Il transmet les charges au calcanéus et à l'avant du pied par l'intermédiaire du naviculaire."),
 ("Calcanéus (calcaneum)","Sous le talus, à l'arrière du pied.","Il constitue l'ossature du talon. La tubérosité postérieure reçoit le tendon calcanéen ; sa partie antérieure rencontre le cuboïde."),
 ("Naviculaire (scaphoïde du pied)","Côté médial du médio-pied, en avant du talus.","Il s'interpose entre la tête du talus et les cunéiformes. Il participe à la continuité de la voûte longitudinale médiale."),
 ("Cuboïde","Côté latéral du médio-pied.","Interposé entre le calcanéus et les métatarsiens latéraux, il contribue au soutien du bord externe du pied. Une gouttière plantaire guide le tendon du long fibulaire."),
 ("Cunéiforme médial","Médio-pied, du côté du premier rayon.","Il relie le naviculaire à la région de la base du premier métatarsien. Sa géométrie participe à la stabilité de la voûte médiale."),
 ("Cunéiforme intermédiaire","Entre les deux autres cunéiformes.","Sa face distale se rapporte principalement au deuxième métatarsien. Il contribue à l'organisation du centre de la voûte transversale."),
 ("Cunéiforme latéral","Médio-pied, près du cuboïde.","Il est notamment en rapport avec le troisième métatarsien. Il relie la région centrale du tarse à l'avant-pied.")
]
hand_digits=["pouce","index","majeur","annulaire","auriculaire"]
foot_digits=["hallux (gros orteil)","deuxième orteil","troisième orteil","quatrième orteil","cinquième orteil"]
hand_roles=[
 "Le premier rayon, court et mobile, permet l'opposition du pouce aux autres doigts.",
 "Le deuxième rayon est relativement stable à sa base et participe à la pince de précision.",
 "Le troisième rayon forme un axe central de la main pendant la préhension.",
 "Le quatrième rayon participe à l'enroulement de la paume lors de la prise.",
 "Le cinquième rayon contribue à l'adaptation de la main autour d'un objet."
]
foot_roles=[
 "Le premier rayon contribue fortement à l'appui antérieur et à la propulsion.",
 "Le deuxième rayon est ancré dans la région des cunéiformes ; il participe au soutien central de l'avant-pied.",
 "Le troisième rayon contribue à distribuer les pressions sous l'avant-pied.",
 "Le quatrième rayon participe à l'adaptation du bord latéral de l'avant-pied au sol.",
 "La base du cinquième métatarsien porte un relief latéral d'insertion tendineuse ; le rayon contribue au soutien latéral."
]
idx={p["id"]:p for p in parts}
for side in ("droit","gauche"):
    side_name="droite" if side=="droit" else "gauche"
    for prefix,data,src,region in [("carp",carpal_detail,"8-2-bones-of-the-upper-limb","Main"),("tars",tarsal_detail,"8-4-bones-of-the-lower-limb","Pied")]:
        for i,(name,loc,detail) in enumerate(data):
            id=f"{prefix}_{side}_{i}"
            idx[id]["aliases"]=name
            idx[id]["location"]=loc+" Côté "+side+"."
            expansions[id]=(src,"Morphologie et rapports : "+detail+"\nRôle : "+("cet os accompagne la mobilité ou la stabilité du complexe du poignet." if prefix=="carp" else "cet os participe aux appuis et aux articulations du pied."))
    for limb,digits,roles,src in [("hand",hand_digits,hand_roles,"8-2-bones-of-the-upper-limb"),("foot",foot_digits,foot_roles,"8-4-bones-of-the-lower-limb")]:
        for digit,(name,role) in enumerate(zip(digits,roles),1):
            id=f"meta_{limb}_{side}_{digit}"
            idx[id]["aliases"]=name
            idx[id]["location"]=("Paume" if limb=="hand" else "Avant-pied")+", rayon "+str(digit)+" ("+name+"), côté "+side+"."
            detail=("La base proximale s'articule avec le carpe ; la tête distale reçoit la première phalange du doigt." if limb=="hand" else "La base proximale est en rapport avec le tarse ; la tête distale s'articule avec la première phalange de l'orteil.")
            expansions[id]=(src,"Architecture : "+detail+" La diaphyse relie ces deux extrémités.\nRôle : "+role)
            stages=["proximale","distale"] if digit==1 else ["proximale","moyenne","distale"]
            for j,stage in enumerate(stages):
                id=f"ph_{limb}_{side}_{digit}_{j}"
                p=idx[id]
                p["aliases"]=name+" "+stage
                p["name"]="Phalange "+stage+" · "+name+" · "+side
                p["location"]=("Doigt : " if limb=="hand" else "Orteil : ")+name+", côté "+side+"."
                if stage=="proximale":
                    relation="Sa base s'articule avec la tête du "+("métacarpien" if limb=="hand" else "métatarsien")+" correspondant. Sa tête rencontre la phalange suivante."
                elif stage=="moyenne":
                    relation="Elle s'interpose entre les phalanges proximale et distale. Ses deux extrémités participent aux articulations interphalangiennes."
                else:
                    relation="Elle termine le rayon. Sa base s'articule avec le segment précédent ; son extrémité soutient les tissus de la pointe et du lit unguéal."
                special="Il n'existe normalement que deux phalanges dans ce rayon." if digit==1 else "Ce rayon comporte habituellement trois phalanges (des variations sont possibles)."
                expansions[id]=(src,"Rapports : "+relation+"\nOrganisation : "+special+" "+role)
    for bone_id,name,loc,detail in [
        ("scapula","Omoplate","Arrière de la ceinture scapulaire.","La glène reçoit la tête humérale. L'épine se prolonge par l'acromion ; le processus coracoïde forme un site d'attache pour des muscles et ligaments."),
        ("lacrimal","Os lacrymal","Paroi interne de l'orbite.","Sa région antérieure participe à la fosse du sac lacrymal. Il est entouré notamment par le maxillaire et l'ethmoïde."),
        ("palatine","Os palatin","Arrière de la cavité nasale.","Sa lame horizontale complète le palais dur ; sa lame perpendiculaire participe à la paroi de la cavité nasale."),
        ("concha","Cornet nasal inférieur","Paroi latérale de la cavité nasale.","Cette lame osseuse incurvée est indépendante de l'ethmoïde. Elle soutient la muqueuse qui participe au réchauffement et à l'humidification de l'air.")
    ]:
        id=f"{bone_id}_{side}"
        idx[id]["aliases"]=name
        idx[id]["location"]=loc+" Côté "+side+"."
        expansions[id]=("8-1-the-pectoral-girdle" if bone_id=="scapula" else "7-2-the-skull",detail)
# V6: internal organs, named vessels, nervous structures and linked fiches.
from organ_catalog_v6 import enrich
enrich(parts, expansions, part, organ, ell, seg)
from organ_catalog_v7 import enrich_v7
enrich_v7(parts, expansions, part, ell, seg)
from muscle_catalog_v10 import enrich_v10
enrich_v10(parts, expansions)
from muscle_catalog_v11 import enrich_v11
enrich_v11(parts, expansions, part)
from muscle_catalog_v12 import enrich_v12
enrich_v12(parts, expansions, part)
from muscle_catalog_v13 import enrich_v13
enrich_v13(parts, expansions, part)
from muscle_catalog_v14 import enrich_v14
enrich_v14(parts, expansions, part)
from anatomy_catalog_v15 import enrich_v15
enrich_v15(parts, expansions, part)
from brain_catalog_v16 import enrich_v16
enrich_v16(parts, expansions, part)
from female_catalog_v17 import enrich_v17
enrich_v17(parts, expansions, part)
from thorax_catalog_v18 import enrich_v18
enrich_v18(parts, expansions, part)
from pelvis_catalog_v19 import enrich_v19
enrich_v19(parts, expansions, part)
from ligament_catalog_v20 import enrich_v20
enrich_v20(parts, expansions, part)
from cord_catalog_v21 import enrich_v21
enrich_v21(parts, expansions, part)
from genital_catalog_v22 import enrich_v22
enrich_v22(parts, expansions, part)
from duct_catalog_v23 import enrich_v23
enrich_v23(parts, expansions, part)
from heart_catalog_v24 import enrich_v24
enrich_v24(parts, expansions, part)
from eye_catalog_v25 import enrich_v25
enrich_v25(parts, expansions, part)
from kidney_catalog_v26 import enrich_v26
enrich_v26(parts, expansions, part)
from larynx_catalog_v27 import enrich_v27
enrich_v27(parts, expansions, part)
from lung_catalog_v28 import enrich_v28
enrich_v28(parts, expansions, part)
from liver_catalog_v29 import enrich_v29
enrich_v29(parts, expansions, part)
from digestive_catalog_v30 import enrich_v30
enrich_v30(parts, expansions, part)
from eye_muscle_catalog_v31 import enrich_v31
enrich_v31(parts, expansions, part)
from lymphatic_catalog_v32 import enrich_v32
enrich_v32(parts, expansions, part)
from fuller_catalog_v34 import enrich_v34
enrich_v34(parts)
from fuller_catalog_v35 import enrich_v35
enrich_v35(parts)
from fuller_catalog_v37 import enrich_v37
enrich_v37(parts)
for p in parts:
    p["review_status"]="introduction_non_validee"
    p["detail"]=""
    if p["id"] in expansions:
        src,detail=expansions[p["id"]]
        p["source"]=BASE+src
        p["detail"]=detail
assert len({p["id"] for p in parts})==len(parts)
(ROOT/"data/catalog.json").write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding="utf-8")
print("Structures =",len(parts),"; os = 206")
