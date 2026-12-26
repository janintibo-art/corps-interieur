"""V20 : ligaments et ménisques du genou, ligaments de l'utérus et de l'ovaire."""
JOINT="9-6-anatomy-of-selected-synovial-joints"
OVARIAN="27-2-anatomy-and-physiology-of-the-ovarian-reproductive-system"
IVORY="#cdb98f"
CARTILAGE="#6aa9bd"
# clé : nom, emplacement, rôle, structure, détail, liens (« @ » : même côté), autres noms, accord au féminin
KNEE={
"ligament_cruciate_anterior":("Ligament croisé antérieur","Au centre du genou, du fémur à l'avant du plateau tibial","Empêche le tibia de glisser vers l'avant et limite sa rotation.","Bande fibreuse tendue entre le condyle latéral du fémur et le tibia.","Il croise le ligament croisé postérieur, d'où leur nom. Il peut se rompre lors d'un pivot ou d'une réception de saut.",["@femur","@tibia","@ligament_cruciate_posterior"],"LCA ACL croisés"),
"ligament_cruciate_posterior":("Ligament croisé postérieur","Au centre du genou, du fémur à l'arrière du plateau tibial","Empêche le tibia de glisser vers l'arrière.","Bande fibreuse tendue entre le condyle médial du fémur et le tibia.","Il est plus épais que le ligament croisé antérieur et se rompt moins souvent.",["@femur","@tibia"],"LCP PCL croisés"),
"ligament_collateral_tibial":("Ligament collatéral tibial","Côté interne du genou, du fémur au tibia","Empêche le genou de s'ouvrir vers l'intérieur.","Bande fibreuse large et plate.","Aussi appelé ligament latéral interne. Il adhère au ménisque médial, qui est donc moins mobile que le latéral.",["@femur","@tibia","@meniscus_medial"],"LLI collatéral médial MCL entorse"),
"ligament_collateral_fibular":("Ligament collatéral fibulaire","Côté externe du genou, du fémur à la tête de la fibula","Empêche le genou de s'ouvrir vers l'extérieur.","Cordon fibreux étroit.","Aussi appelé ligament latéral externe. Il reste séparé du ménisque latéral.",["@femur","@fibula"],"LLE collatéral latéral LCL entorse"),
"ligament_anterolateral":("Ligament antérolatéral du genou","Côté externe du genou, du fémur au bord du tibia","Participe à limiter la rotation interne du tibia.","Bande fibreuse mince.","Son aspect varie beaucoup d'une personne à l'autre et son rôle exact est encore discuté.",["@femur","@tibia","@ligament_collateral_fibular","@ligament_cruciate_anterior"],"LAL ALL"),
"ligament_patellar":("Ligament patellaire","De la pointe de la patella à la tubérosité du tibia","Transmet au tibia la force du quadriceps pour étendre le genou.","Bande fibreuse épaisse, prolongement du tendon du quadriceps.","On l'appelle aussi tendon rotulien. C'est lui que l'on percute pour tester le réflexe du genou.",["@patella","@tibia","@quadriceps"],"tendon rotulien rotule"),
"meniscus_medial":("Ménisque médial","Sur le plateau tibial, côté interne","Répartit les charges et stabilise le fémur sur le tibia.","Anneau ouvert de fibrocartilage, en forme de C.","Il est attaché au ligament collatéral tibial. Seule sa partie périphérique est bien vascularisée.",["@tibia","@femur","@meniscus_lateral"],"ménisque interne fibrocartilage"),
"meniscus_lateral":("Ménisque latéral","Sur le plateau tibial, côté externe","Répartit les charges et stabilise le fémur sur le tibia.","Anneau de fibrocartilage presque fermé.","Plus mobile que le ménisque médial, il recule quand le genou se plie.",["@tibia","@femur"],"ménisque externe fibrocartilage"),
}
UTERUS={
"ligament_uterus_round":("Ligament rond de l'utérus","De l'angle de l'utérus vers le canal inguinal","Aide à garder l'utérus incliné vers l'avant.","Cordon fibreux et musculaire lisse.","Il traverse le canal inguinal et se termine dans la grande lèvre. Il s'étire pendant la grossesse.",["uterus","ligament_uterus_broad","@ligament_inguinal"],"ligament rond grossesse"),
"ligament_uterosacral":("Ligament utéro-sacré","Du col de l'utérus au sacrum","Retient le col de l'utérus en arrière.","Bande de tissu conjonctif et de muscle lisse.","Il passe à côté du rectum.",["uterus","sacrum","rectum_organ"],"ligament utérosacré endométriose"),
"ligament_uterus_cardinal":("Ligament cardinal de l'utérus","Du col de l'utérus vers la paroi latérale du bassin","Soutient le col de l'utérus et le haut du vagin.","Épaississement du tissu conjonctif, à la base du ligament large.","L'artère utérine y chemine en passant au-dessus de l'uretère.",["uterus","vagina","ligament_uterus_broad"],"Mackenrodt cervical transverse"),
"ligament_ovary_suspensory":("Ligament suspenseur de l'ovaire","De l'ovaire à la paroi du bassin","Relie l'ovaire à la paroi et conduit ses vaisseaux.","Repli du péritoine.","Il contient l'artère, la veine et les nerfs de l'ovaire. On le nomme aussi ligament infundibulo-pelvien.",["@ovary"],"lombo-ovarien infundibulopelvien"),
"ligament_ovary":("Ligament propre de l'ovaire","De l'ovaire à l'angle de l'utérus","Relie l'ovaire à l'utérus.","Cordon fibreux.","Il se situe dans le ligament large, sous la trompe utérine.",["@ovary","uterus","@uterine_tube"],"utéro-ovarien"),
}

def enrich_v20(parts,expansions,part):
    idx={p["id"]:p for p in parts}; links={}
    def add(ident,name,system,region,loc,func,structure,detail,source,related,aliases,sex,**extra):
        part(ident,name,system,region,loc,func,structure,[],source,sex)
        parts[-1].update(source_required=True,aliases="ligament "+aliases,**extra)
        expansions[ident]=(source,detail); idx[ident]=parts[-1]; links[ident]=related
    for side in ("droit","gauche"):
        same=lambda targets:[t[1:]+"_"+side if t[0]=="@" else t for t in targets]
        for key,(name,loc,func,structure,detail,related,aliases) in KNEE.items():
            extra={"cartilage":True,"color":CARTILAGE} if key.startswith("meniscus") else {"ligament":True,"color":IVORY}
            add(f"{key}_{side}",f"{name} · {side}","skeleton","Genou",loc+" · genou "+side,func,structure,detail,JOINT,same(related),aliases+" genou","both",**extra)
        for key,(name,loc,func,structure,detail,related,aliases) in UTERUS.items():
            add(f"{key}_{side}",f"{name} · {side}","reproductive","Bassin",loc+" · côté "+side,func,structure,detail,OVARIAN,same(related),aliases,"female",color=IVORY)
    add("ligament_uterus_broad","Ligament large de l'utérus","reproductive","Bassin","De chaque côté de l'utérus, jusqu'aux parois du bassin","Relie l'utérus, les trompes et les ovaires aux parois du bassin.","Double repli du péritoine, tendu comme un drap.",
        "Il enveloppe l'utérus et les trompes : il n'apparaît donc que lorsqu'il est choisi dans le catalogue, pour ne pas les cacher.",OVARIAN,["uterus","uterine_tube_droit","uterine_tube_gauche","ovary_droit","ovary_gauche"],"péritoine mésosalpinx mésovarium","female",color=IVORY,detail_only=True)
    for ident,targets in links.items():
        for target in targets:
            assert target in idx,(ident,target)
            for a,b in ((ident,target),(target,ident)):
                idx[a].setdefault("related",[])
                if b not in idx[a]["related"]: idx[a]["related"].append(b)
