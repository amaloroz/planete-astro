# Textes des pages compatibilité (78 duos). Combinaison : éléments + écart entre signes + ce que chaque signe apporte.
ELEM = {"Bélier":"Feu","Lion":"Feu","Sagittaire":"Feu","Taureau":"Terre","Vierge":"Terre","Capricorne":"Terre",
        "Gémeaux":"Air","Balance":"Air","Verseau":"Air","Cancer":"Eau","Scorpion":"Eau","Poissons":"Eau"}

# Paire d'éléments : (ce qui rapproche, ce qui coince)
EL = {
("Feu","Feu"):("Deux tempéraments qui vont vite et aiment vivre fort. On rit, on bouge, on se lance des défis : l'ennui n'a aucune chance.",
               "Deux caractères qui veulent avoir le dernier mot. Les disputes montent vite… et personne ne veut faire le premier pas."),
("Feu","Terre"):("L'un donne l'élan, l'autre construit. Ensemble, les idées deviennent enfin des projets concrets.",
                 "L'un trouve l'autre trop lent, l'autre le trouve trop pressé. Il faut accepter de ne pas avancer au même rythme."),
("Feu","Air"):("Le duo le plus pétillant : l'Air souffle sur le Feu et l'entretient. Conversations, sorties, projets fous : ça circule.",
               "Beaucoup d'envies, peu de suivi. Les promesses s'envolent si personne ne garde les pieds sur terre."),
("Feu","Eau"):("Une attirance forte, presque magnétique : l'un réchauffe, l'autre adoucit. Les émotions sont intenses.",
               "Le Feu parle sans filtre, l'Eau se blesse en silence. Un mot de trop peut laisser des traces longtemps."),
("Terre","Terre"):("Deux personnes fiables qui aiment le concret. On construit du solide : maison, budget, habitudes rassurantes.",
                   "Le risque, c'est la routine. À force de prudence, on oublie de se surprendre."),
("Terre","Air"):("L'Air apporte les idées et la légèreté, la Terre la méthode. Chacun ouvre à l'autre un monde qu'il ne connaît pas.",
                 "L'un veut des preuves, l'autre veut du changement. On peut vite se trouver ennuyeux ou instable."),
("Terre","Eau"):("Un duo tendre et protecteur. La Terre rassure, l'Eau donne de la douceur : c'est un vrai cocon.",
                 "On peut se refermer à deux et ruminer en silence. Il faut oser dire les choses avant qu'elles pèsent."),
("Air","Air"):("Deux esprits curieux qui ne s'ennuient jamais. On parle de tout, on rit beaucoup, on se comprend vite.",
               "Beaucoup de mots, peu d'émotions montrées. Les vrais sujets peuvent rester en surface."),
("Air","Eau"):("L'Air aide l'Eau à prendre du recul, l'Eau apprend à l'Air à ressentir. Ensemble, ils se complètent.",
               "L'un analyse, l'autre ressent. Le premier trouve l'autre trop sensible, le second se sent incompris."),
("Eau","Eau"):("Une complicité profonde, presque sans mots. On se devine, on se protège, on se comprend d'un regard.",
               "Les humeurs s'additionnent. Quand l'un va mal, l'autre plonge aussi : il faut savoir respirer chacun de son côté."),
}

# Écart entre les deux signes (0 à 6)
ASP = {
0:("Le même signe","Un miroir : vous vous comprenez sans explication… et vous voyez chez l'autre vos propres défauts.",(3,4,3),
   "Gardez chacun un jardin secret : une passion, des amis, un moment à soi. C'est ce qui garde l'attirance vivante."),
1:("Signes voisins","Vous êtes voisins dans le zodiaque : très différents, mais chacun a quelque chose à apprendre de l'autre.",(3,3,4),
   "Ne cherchez pas à changer l'autre : sa différence est justement ce qui vous fait avancer."),
2:("Une belle entente","Vos signes sont « amis » : la relation est facile, joyeuse, et l'amitié peut devenir amour sans effort.",(4,5,4),
   "Prévoyez des projets à deux : cette entente fleurit quand elle a un but commun."),
3:("Un duo qui frotte","Vos signes sont en tension : ça frotte, ça pique… mais c'est aussi ce qui crée l'étincelle.",(3,2,3),
   "Choisissez vos combats : sur les petites choses, lâchez. Sur l'essentiel, parlez calmement, jamais à chaud."),
4:("Un duo très harmonieux","Vos signes partagent le même élément : vous parlez la même langue et vous vous sentez vite chez vous l'un avec l'autre.",(5,5,4),
   "Attention à la facilité : surprenez-vous, sortez de vos habitudes, même dans un couple qui roule."),
5:("Un duo à apprivoiser","Vos signes n'ont presque rien en commun : il faut un temps d'adaptation, mais la curiosité peut tout changer.",(2,3,3),
   "Expliquez ce dont vous avez besoin, même si ça vous semble évident : l'autre ne le devine pas."),
6:("Les opposés qui s'attirent","Vous êtes face à face dans le zodiaque : une attirance forte, comme deux aimants. Chacun a ce qui manque à l'autre.",(4,3,4),
   "Trouvez le juste milieu : ni tout à sa façon, ni tout à la vôtre. Le compromis est votre super-pouvoir."),
}

# Ce que chaque signe apporte / ce dont il a besoin dans un duo
APP = {
"Bélier":("de l'élan, de la franchise et l'envie d'oser","qu'on le suive dans ses idées sans l'étouffer"),
"Taureau":("de la stabilité, de la tendresse et le goût des bonnes choses","du temps, de la fidélité et pas de changement brutal"),
"Gémeaux":("de la légèreté, de l'humour et mille sujets de conversation","de la liberté et de la nouveauté"),
"Cancer":("de la douceur, de la protection et un vrai cocon","qu'on le rassure et qu'on prenne soin de lui"),
"Lion":("de la chaleur, de la générosité et une énergie contagieuse","d'être admiré et remercié"),
"Vierge":("de l'attention aux détails, de l'aide concrète et de la fiabilité","de l'ordre, du calme et des gestes plutôt que des grands mots"),
"Balance":("de l'harmonie, du charme et le sens du compromis","de la douceur, de l'équilibre et pas de conflit permanent"),
"Scorpion":("de la passion, de la loyauté et une grande profondeur","de la sincérité totale et de l'exclusivité"),
"Sagittaire":("de l'optimisme, des projets et le goût de l'aventure","de l'espace et des horizons nouveaux"),
"Capricorne":("du sérieux, de la persévérance et une vraie solidité","du respect, des objectifs et de la patience"),
"Verseau":("de l'originalité, de l'amitié et des idées neuves","de l'indépendance et d'un partenaire qui soit aussi un ami"),
"Poissons":("de la sensibilité, de l'imagination et une grande bonté","de la douceur, du rêve et qu'on ne le brusque pas"),
}
