import streamlit as st
import math
current_level = 2
xp_to_next = 1
you_care = False
trainer_faint = False
xp_share_on = True
ot = True
diff_lang = False
lucky_egg = False
past_evo_level = False
high_friendship = False
exp_opower_name = 'None'
exp_opower = 0
xp_types_dict = {'Bulbasaur': 'Medium Slow', 'Ivysaur': 'Medium Slow', 'Venusaur': 'Medium Slow', 'Charmander': 'Medium Slow', 'Charmeleon': 'Medium Slow', 'Charizard': 'Medium Slow', 'Squirtle': 'Medium Slow', 'Wartortle': 'Medium Slow', 'Blastoise': 'Medium Slow', 'Caterpie': 'Medium Fast', 'Metapod': 'Medium Fast', 'Butterfree': 'Medium Fast', 'Weedle': 'Medium Fast', 'Kakuna': 'Medium Fast', 'Beedrill': 'Medium Fast', 'Pidgey': 'Medium Slow', 'Pidgeotto': 'Medium Slow', 'Pidgeot': 'Medium Slow', 'Rattata': 'Medium Fast', 'Raticate': 'Medium Fast', 'Spearow': 'Medium Fast', 'Fearow': 'Medium Fast', 'Ekans': 'Medium Fast', 'Arbok': 'Medium Fast', 'Pikachu': 'Medium Fast', 'Raichu': 'Medium Fast', 'Sandshrew': 'Medium Fast', 'Sandslash': 'Medium Fast', 'Nidoran♀': 'Medium Slow', 'Nidoran♂':'Medium Slow', 'Nidorina': 'Medium Slow', 'Nidoqueen': 'Medium Slow', 'Nidorino': 'Medium Slow', 'Nidoking': 'Medium Slow', 'Clefairy': 'Fast', 'Clefable': 'Fast', 'Vulpix': 'Medium Fast', 'Ninetales': 'Medium Fast', 'Jigglypuff': 'Fast', 'Wigglytuff': 'Fast', 'Zubat': 'Medium Fast', 'Golbat': 'Medium Fast', 'Oddish': 'Medium Slow', 'Gloom': 'Medium Slow', 'Vileplume': 'Medium Slow', 'Paras': 'Medium Fast', 'Parasect': 'Medium Fast', 'Venonat': 'Medium Fast', 'Venomoth': 'Medium Fast', 'Diglett': 'Medium Fast', 'Dugtrio': 'Medium Fast', 'Meowth': 'Medium Fast', 'Persian': 'Medium Fast', 'Psyduck': 'Medium Fast', 'Golduck': 'Medium Fast', 'Mankey': 'Medium Fast', 'Primeape': 'Medium Fast', 'Growlithe': 'Slow', 'Arcanine': 'Slow', 'Poliwag': 'Medium Slow', 'Poliwhirl': 'Medium Slow', 'Poliwrath': 'Medium Slow', 'Abra': 'Medium Slow', 'Kadabra': 'Medium Slow', 'Alakazam': 'Medium Slow', 'Machop': 'Medium Slow', 'Machoke': 'Medium Slow', 'Machamp': 'Medium Slow', 'Bellsprout': 'Medium Slow', 'Weepinbell': 'Medium Slow', 'Victreebel': 'Medium Slow', 'Tentacool': 'Slow', 'Tentacruel': 'Slow', 'Geodude': 'Medium Slow', 'Graveler': 'Medium Slow', 'Golem': 'Medium Slow', 'Ponyta': 'Medium Fast', 'Rapidash': 'Medium Fast', 'Slowpoke': 'Medium Fast', 'Slowbro': 'Medium Fast', 'Magnemite': 'Medium Fast', 'Magneton': 'Medium Fast', "Farfetch'd": 'Medium Fast', 'Doduo': 'Medium Fast', 'Dodrio': 'Medium Fast', 'Seel': 'Medium Fast', 'Dewgong': 'Medium Fast', 'Grimer': 'Medium Fast', 'Muk': 'Medium Fast', 'Shellder': 'Slow', 'Cloyster': 'Slow', 'Gastly': 'Medium Slow', 'Haunter': 'Medium Slow', 'Gengar': 'Medium Slow', 'Onix': 'Medium Fast', 'Drowzee': 'Medium Fast', 'Hypno': 'Medium Fast', 'Krabby': 'Medium Fast', 'Kingler': 'Medium Fast', 'Voltorb': 'Medium Fast', 'Electrode': 'Medium Fast', 'Exeggcute': 'Slow', 'Exeggutor': 'Slow', 'Cubone': 'Medium Fast', 'Marowak': 'Medium Fast', 'Hitmonlee': 'Medium Fast', 'Hitmonchan': 'Medium Fast', 'Lickitung': 'Medium Fast', 'Koffing': 'Medium Fast', 'Weezing': 'Medium Fast', 'Rhyhorn': 'Slow', 'Rhydon': 'Slow', 'Chansey': 'Fast', 'Tangela': 'Medium Fast', 'Kangaskhan': 'Medium Fast', 'Horsea': 'Medium Fast', 'Seadra': 'Medium Fast', 'Goldeen': 'Medium Fast', 'Seaking': 'Medium Fast', 'Staryu': 'Slow', 'Starmie': 'Slow', 'Mr. Mime': 'Medium Fast', 'Scyther': 'Medium Fast', 'Jynx': 'Medium Fast', 'Electabuzz': 'Medium Fast', 'Magmar': 'Medium Fast', 'Pinsir': 'Slow', 'Tauros': 'Slow', 'Magikarp': 'Slow', 'Gyarados': 'Slow', 'Lapras': 'Slow', 'Ditto': 'Medium Fast', 'Eevee': 'Medium Fast', 'Vaporeon': 'Medium Fast', 'Jolteon': 'Medium Fast', 'Flareon': 'Medium Fast', 'Porygon': 'Medium Fast', 'Omanyte': 'Medium Fast', 'Omastar': 'Medium Fast', 'Kabuto': 'Medium Fast', 'Kabutops': 'Medium Fast', 'Aerodactyl': 'Slow', 'Snorlax': 'Slow', 'Articuno': 'Slow', 'Zapdos': 'Slow', 'Moltres': 'Slow', 'Dratini': 'Slow', 'Dragonair': 'Slow', 'Dragonite': 'Slow', 'Mewtwo': 'Slow', 'Mew': 'Medium Slow', 'Chikorita': 'Medium Slow', 'Bayleef': 'Medium Slow', 'Meganium': 'Medium Slow', 'Cyndaquil': 'Medium Slow', 'Quilava': 'Medium Slow', 'Typhlosion': 'Medium Slow', 'Totodile': 'Medium Slow', 'Croconaw': 'Medium Slow', 'Feraligatr': 'Medium Slow', 'Sentret': 'Medium Fast', 'Furret': 'Medium Fast', 'Hoothoot': 'Medium Fast', 'Noctowl': 'Medium Fast', 'Ledyba': 'Fast', 'Ledian': 'Fast', 'Spinarak': 'Fast', 'Ariados': 'Fast', 'Crobat': 'Medium Fast', 'Chinchou': 'Slow', 'Lanturn': 'Slow', 'Pichu': 'Medium Fast', 'Cleffa': 'Fast', 'Igglybuff': 'Fast', 'Togepi': 'Fast', 'Togetic': 'Fast', 'Natu': 'Medium Fast', 'Xatu': 'Medium Fast', 'Mareep': 'Medium Slow', 'Flaaffy': 'Medium Slow', 'Ampharos': 'Medium Slow', 'Bellossom': 'Medium Slow', 'Marill': 'Fast', 'Azumarill': 'Fast', 'Sudowoodo': 'Medium Fast', 'Politoed': 'Medium Slow', 'Hoppip': 'Medium Slow', 'Skiploom': 'Medium Slow', 'Jumpluff': 'Medium Slow', 'Aipom': 'Fast', 'Sunkern': 'Medium Slow', 'Sunflora': 'Medium Slow', 'Yanma': 'Medium Fast', 'Wooper': 'Medium Fast', 'Quagsire': 'Medium Fast', 'Espeon': 'Medium Fast', 'Umbreon': 'Medium Fast', 'Murkrow': 'Medium Slow', 'Slowking': 'Medium Fast', 'Misdreavus': 'Fast', 'Unown': 'Medium Fast', 'Wobbuffet': 'Medium Fast', 'Girafarig': 'Medium Fast', 'Pineco': 'Medium Fast', 'Forretress': 'Medium Fast', 'Dunsparce': 'Medium Fast', 'Gligar': 'Medium Slow', 'Steelix': 'Medium Fast', 'Snubbull': 'Fast', 'Granbull': 'Fast', 'Qwilfish': 'Medium Fast', 'Scizor': 'Medium Fast', 'Shuckle': 'Medium Slow', 'Heracross': 'Slow', 'Sneasel': 'Medium Slow', 'Teddiursa': 'Medium Fast', 'Ursaring': 'Medium Fast', 'Slugma': 'Medium Fast', 'Magcargo': 'Medium Fast', 'Swinub': 'Slow', 'Piloswine': 'Slow', 'Corsola': 'Fast', 'Remoraid': 'Medium Fast', 'Octillery': 'Medium Fast', 'Delibird': 'Fast', 'Mantine': 'Slow', 'Skarmory': 'Slow', 'Houndour': 'Slow', 'Houndoom': 'Slow', 'Kingdra': 'Medium Fast', 'Phanpy': 'Medium Fast', 'Donphan': 'Medium Fast', 'Porygon2': 'Medium Fast', 'Stantler': 'Slow', 'Smeargle': 'Fast', 'Tyrogue': 'Medium Fast', 'Hitmontop': 'Medium Fast', 'Smoochum': 'Medium Fast', 'Elekid': 'Medium Fast', 'Magby': 'Medium Fast', 'Miltank': 'Slow', 'Blissey': 'Fast', 'Raikou': 'Slow', 'Entei': 'Slow', 'Suicune': 'Slow', 'Larvitar': 'Slow', 'Pupitar': 'Slow', 'Tyranitar': 'Slow', 'Lugia': 'Slow', 'Ho-Oh': 'Slow', 'Celebi': 'Medium Slow', 'Treecko': 'Medium Slow', 'Grovyle': 'Medium Slow', 'Sceptile': 'Medium Slow', 'Torchic': 'Medium Slow', 'Combusken': 'Medium Slow', 'Blaziken': 'Medium Slow', 'Mudkip': 'Medium Slow', 'Marshtomp': 'Medium Slow', 'Swampert': 'Medium Slow', 'Poochyena': 'Medium Fast', 'Mightyena': 'Medium Fast', 'Zigzagoon': 'Medium Fast', 'Linoone': 'Medium Fast', 'Wurmple': 'Medium Fast', 'Silcoon': 'Medium Fast', 'Beautifly': 'Medium Fast', 'Cascoon': 'Medium Fast', 'Dustox': 'Medium Fast', 'Lotad': 'Medium Slow', 'Lombre': 'Medium Slow', 'Ludicolo': 'Medium Slow', 'Seedot': 'Medium Slow', 'Nuzleaf': 'Medium Slow', 'Shiftry': 'Medium Slow', 'Taillow': 'Medium Slow', 'Swellow': 'Medium Slow', 'Wingull': 'Medium Fast', 'Pelipper': 'Medium Fast', 'Ralts': 'Slow', 'Kirlia': 'Slow', 'Gardevoir': 'Slow', 'Surskit': 'Medium Fast', 'Masquerain': 'Medium Fast', 'Shroomish': 'Fluctuating', 'Breloom': 'Fluctuating', 'Slakoth': 'Slow', 'Vigoroth': 'Slow', 'Slaking': 'Slow', 'Nincada': 'Erratic', 'Ninjask': 'Erratic', 'Shedinja': 'Erratic', 'Whismur': 'Medium Slow', 'Loudred': 'Medium Slow', 'Exploud': 'Medium Slow', 'Makuhita': 'Fluctuating', 'Hariyama': 'Fluctuating', 'Azurill': 'Fast', 'Nosepass': 'Medium Fast', 'Skitty': 'Fast', 'Delcatty': 'Fast', 'Sableye': 'Medium Slow', 'Mawile': 'Fast', 'Aron': 'Slow', 'Lairon': 'Slow', 'Aggron': 'Slow', 'Meditite': 'Medium Fast', 'Medicham': 'Medium Fast', 'Electrike': 'Slow', 'Manectric': 'Slow', 'Plusle': 'Medium Fast', 'Minun': 'Medium Fast', 'Volbeat': 'Erratic', 'Illumise': 'Fluctuating', 'Roselia': 'Medium Slow', 'Gulpin': 'Fluctuating', 'Swalot': 'Fluctuating', 'Carvanha': 'Slow', 'Sharpedo': 'Slow', 'Wailmer': 'Fluctuating', 'Wailord': 'Fluctuating', 'Numel': 'Medium Fast', 'Camerupt': 'Medium Fast', 'Torkoal': 'Medium Fast', 'Spoink': 'Fast', 'Grumpig': 'Fast', 'Spinda': 'Fast', 'Trapinch': 'Medium Slow', 'Vibrava': 'Medium Slow', 'Flygon': 'Medium Slow', 'Cacnea': 'Medium Slow', 'Cacturne': 'Medium Slow', 'Swablu': 'Erratic', 'Altaria': 'Erratic', 'Zangoose': 'Erratic', 'Seviper': 'Fluctuating', 'Lunatone': 'Fast', 'Solrock': 'Fast', 'Barboach': 'Medium Fast', 'Whiscash': 'Medium Fast', 'Corphish': 'Fluctuating', 'Crawdaunt': 'Fluctuating', 'Baltoy': 'Medium Fast', 'Claydol': 'Medium Fast', 'Lileep': 'Erratic', 'Cradily': 'Erratic', 'Anorith': 'Erratic', 'Armaldo': 'Erratic', 'Feebas': 'Erratic', 'Milotic': 'Erratic', 'Castform': 'Medium Fast', 'Kecleon': 'Medium Slow', 'Shuppet': 'Fast', 'Banette': 'Fast', 'Duskull': 'Fast', 'Dusclops': 'Fast', 'Tropius': 'Slow', 'Chimecho': 'Fast', 'Absol': 'Medium Slow', 'Wynaut': 'Medium Fast', 'Snorunt': 'Medium Fast', 'Glalie': 'Medium Fast', 'Spheal': 'Medium Slow', 'Sealeo': 'Medium Slow', 'Walrein': 'Medium Slow', 'Clamperl': 'Erratic', 'Huntail': 'Erratic', 'Gorebyss': 'Erratic', 'Relicanth': 'Slow', 'Luvdisc': 'Fast', 'Bagon': 'Slow', 'Shelgon': 'Slow', 'Salamence': 'Slow', 'Beldum': 'Slow', 'Metang': 'Slow', 'Metagross': 'Slow', 'Regirock': 'Slow', 'Regice': 'Slow', 'Registeel': 'Slow', 'Latias': 'Slow', 'Latios': 'Slow', 'Kyogre': 'Slow', 'Groudon': 'Slow', 'Rayquaza': 'Slow', 'Jirachi': 'Slow', 'Deoxys': 'Slow', 'Turtwig': 'Medium Slow', 'Grotle': 'Medium Slow', 'Torterra': 'Medium Slow', 'Chimchar': 'Medium Slow', 'Monferno': 'Medium Slow', 'Infernape': 'Medium Slow', 'Piplup': 'Medium Slow', 'Prinplup': 'Medium Slow', 'Empoleon': 'Medium Slow', 'Starly': 'Medium Slow', 'Staravia': 'Medium Slow', 'Staraptor': 'Medium Slow', 'Bidoof': 'Medium Fast', 'Bibarel': 'Medium Fast', 'Kricketot': 'Medium Slow', 'Kricketune': 'Medium Slow', 'Shinx': 'Medium Slow', 'Luxio': 'Medium Slow', 'Luxray': 'Medium Slow', 'Budew': 'Medium Slow', 'Roserade': 'Medium Slow', 'Cranidos': 'Erratic', 'Rampardos': 'Erratic', 'Shieldon': 'Erratic', 'Bastiodon': 'Erratic', 'Burmy': 'Medium Fast', 'Wormadam': 'Medium Fast', 'Mothim': 'Medium Fast', 'Combee': 'Medium Slow', 'Vespiquen': 'Medium Slow', 'Pachirisu': 'Medium Fast', 'Buizel': 'Medium Fast', 'Floatzel': 'Medium Fast', 'Cherubi': 'Medium Fast', 'Cherrim': 'Medium Fast', 'Shellos': 'Medium Fast', 'Gastrodon': 'Medium Fast', 'Ambipom': 'Fast', 'Drifloon': 'Fluctuating', 'Drifblim': 'Fluctuating', 'Buneary': 'Medium Fast', 'Lopunny': 'Medium Fast', 'Mismagius': 'Fast', 'Honchkrow': 'Medium Slow', 'Glameow': 'Fast', 'Purugly': 'Fast', 'Chingling': 'Fast', 'Stunky': 'Medium Fast', 'Skuntank': 'Medium Fast', 'Bronzor': 'Medium Fast', 'Bronzong': 'Medium Fast', 'Bonsly': 'Medium Fast', 'Mime Jr.': 'Medium Fast', 'Happiny': 'Fast', 'Chatot': 'Medium Slow', 'Spiritomb': 'Medium Fast', 'Gible': 'Slow', 'Gabite': 'Slow', 'Garchomp': 'Slow', 'Munchlax': 'Slow', 'Riolu': 'Medium Slow', 'Lucario': 'Medium Slow', 'Hippopotas': 'Slow', 'Hippowdon': 'Slow', 'Skorupi': 'Slow', 'Drapion': 'Slow', 'Croagunk': 'Medium Fast', 'Toxicroak': 'Medium Fast', 'Carnivine': 'Slow', 'Finneon': 'Erratic', 'Lumineon': 'Erratic', 'Mantyke': 'Slow', 'Snover': 'Slow', 'Abomasnow': 'Slow', 'Weavile': 'Medium Slow', 'Magnezone': 'Medium Fast', 'Lickilicky': 'Medium Fast', 'Rhyperior': 'Slow', 'Tangrowth': 'Medium Fast', 'Electivire': 'Medium Fast', 'Magmortar': 'Medium Fast', 'Togekiss': 'Fast', 'Yanmega': 'Medium Fast', 'Leafeon': 'Medium Fast', 'Glaceon': 'Medium Fast', 'Gliscor': 'Medium Slow', 'Mamoswine': 'Slow', 'Porygon-Z': 'Medium Fast', 'Gallade': 'Slow', 'Probopass': 'Medium Fast', 'Dusknoir': 'Fast', 'Froslass': 'Medium Fast', 'Rotom': 'Medium Fast', 'Uxie': 'Slow', 'Mesprit': 'Slow', 'Azelf': 'Slow', 'Dialga': 'Slow', 'Palkia': 'Slow', 'Heatran': 'Slow', 'Regigigas': 'Slow', 'Giratina': 'Slow', 'Cresselia': 'Slow', 'Phione': 'Slow', 'Manaphy': 'Slow', 'Darkrai': 'Slow', 'Shaymin': 'Medium Slow', 'Arceus': 'Slow', 'Victini': 'Slow', 'Snivy': 'Medium Slow', 'Servine': 'Medium Slow', 'Serperior': 'Medium Slow', 'Tepig': 'Medium Slow', 'Pignite': 'Medium Slow', 'Emboar': 'Medium Slow', 'Oshawott': 'Medium Slow', 'Dewott': 'Medium Slow', 'Samurott': 'Medium Slow', 'Patrat': 'Medium Fast', 'Watchog': 'Medium Fast', 'Lillipup': 'Medium Slow', 'Herdier': 'Medium Slow', 'Stoutland': 'Medium Slow', 'Purrloin': 'Medium Fast', 'Liepard': 'Medium Fast', 'Pansage': 'Medium Fast', 'Simisage': 'Medium Fast', 'Pansear': 'Medium Fast', 'Simisear': 'Medium Fast', 'Panpour': 'Medium Fast', 'Simipour': 'Medium Fast', 'Munna': 'Fast', 'Musharna': 'Fast', 'Pidove': 'Medium Slow', 'Tranquill': 'Medium Slow', 'Unfezant': 'Medium Slow', 'Blitzle': 'Medium Fast', 'Zebstrika': 'Medium Fast', 'Roggenrola': 'Medium Slow', 'Boldore': 'Medium Slow', 'Gigalith': 'Medium Slow', 'Woobat': 'Medium Fast', 'Swoobat': 'Medium Fast', 'Drilbur': 'Medium Fast', 'Excadrill': 'Medium Fast', 'Audino': 'Fast', 'Timburr': 'Medium Slow', 'Gurdurr': 'Medium Slow', 'Conkeldurr': 'Medium Slow', 'Tympole': 'Medium Slow', 'Palpitoad': 'Medium Slow', 'Seismitoad': 'Medium Slow', 'Throh': 'Medium Fast', 'Sawk': 'Medium Fast', 'Sewaddle': 'Medium Slow', 'Swadloon': 'Medium Slow', 'Leavanny': 'Medium Slow', 'Venipede': 'Medium Slow', 'Whirlipede': 'Medium Slow', 'Scolipede': 'Medium Slow', 'Cottonee': 'Medium Fast', 'Whimsicott': 'Medium Fast', 'Petilil': 'Medium Fast', 'Lilligant': 'Medium Fast', 'Basculin': 'Medium Fast', 'Sandile': 'Medium Slow', 'Krokorok': 'Medium Slow', 'Krookodile': 'Medium Slow', 'Darumaka': 'Medium Slow', 'Darmanitan': 'Medium Slow', 'Maractus': 'Medium Fast', 'Dwebble': 'Medium Fast', 'Crustle': 'Medium Fast', 'Scraggy': 'Medium Fast', 'Scrafty': 'Medium Fast', 'Sigilyph': 'Medium Fast', 'Yamask': 'Medium Fast', 'Cofagrigus': 'Medium Fast', 'Tirtouga': 'Medium Fast', 'Carracosta': 'Medium Fast', 'Archen': 'Medium Fast', 'Archeops': 'Medium Fast', 'Trubbish': 'Medium Fast', 'Garbodor': 'Medium Fast', 'Zorua': 'Medium Slow', 'Zoroark': 'Medium Slow', 'Minccino': 'Fast', 'Cinccino': 'Fast', 'Gothita': 'Medium Slow', 'Gothorita': 'Medium Slow', 'Gothitelle': 'Medium Slow', 'Solosis': 'Medium Slow', 'Duosion': 'Medium Slow', 'Reuniclus': 'Medium Slow', 'Ducklett': 'Medium Fast', 'Swanna': 'Medium Fast', 'Vanillite': 'Slow', 'Vanillish': 'Slow', 'Vanilluxe': 'Slow', 'Deerling': 'Medium Fast', 'Sawsbuck': 'Medium Fast', 'Emolga': 'Medium Fast', 'Karrablast': 'Medium Fast', 'Escavalier': 'Medium Fast', 'Foongus': 'Medium Fast', 'Amoonguss': 'Medium Fast', 'Frillish': 'Medium Fast', 'Jellicent': 'Medium Fast', 'Alomomola': 'Fast', 'Joltik': 'Medium Fast', 'Galvantula': 'Medium Fast', 'Ferroseed': 'Medium Fast', 'Ferrothorn': 'Medium Fast', 'Klink': 'Medium Slow', 'Klang': 'Medium Slow', 'Klinklang': 'Medium Slow', 'Tynamo': 'Slow', 'Eelektrik': 'Slow', 'Eelektross': 'Slow', 'Elgyem': 'Medium Fast', 'Beheeyem': 'Medium Fast', 'Litwick': 'Medium Slow', 'Lampent': 'Medium Slow', 'Chandelure': 'Medium Slow', 'Axew': 'Slow', 'Fraxure': 'Slow', 'Haxorus': 'Slow', 'Cubchoo': 'Medium Fast', 'Beartic': 'Medium Fast', 'Cryogonal': 'Medium Fast', 'Shelmet': 'Medium Fast', 'Accelgor': 'Medium Fast', 'Stunfisk': 'Medium Fast', 'Mienfoo': 'Medium Slow', 'Mienshao': 'Medium Slow', 'Druddigon': 'Medium Fast', 'Golett': 'Medium Fast', 'Golurk': 'Medium Fast', 'Pawniard': 'Medium Fast', 'Bisharp': 'Medium Fast', 'Bouffalant': 'Medium Fast', 'Rufflet': 'Slow', 'Braviary': 'Slow', 'Vullaby': 'Slow', 'Mandibuzz': 'Slow', 'Heatmor': 'Medium Fast', 'Durant': 'Medium Fast', 'Deino': 'Slow', 'Zweilous': 'Slow', 'Hydreigon': 'Slow', 'Larvesta': 'Slow', 'Volcarona': 'Slow', 'Cobalion': 'Slow', 'Terrakion': 'Slow', 'Virizion': 'Slow', 'Tornadus': 'Slow', 'Thundurus': 'Slow', 'Reshiram': 'Slow', 'Zekrom': 'Slow', 'Landorus': 'Slow', 'Kyurem': 'Slow', 'Keldeo': 'Slow', 'Meloetta': 'Slow', 'Genesect': 'Slow', 'Chespin': 'Medium Slow', 'Quilladin': 'Medium Slow', 'Chesnaught': 'Medium Slow', 'Fennekin': 'Medium Slow', 'Braixen': 'Medium Slow', 'Delphox': 'Medium Slow', 'Froakie': 'Medium Slow', 'Frogadier': 'Medium Slow', 'Greninja': 'Medium Slow', 'Bunnelby': 'Medium Fast', 'Diggersby': 'Medium Fast', 'Fletchling': 'Medium Slow', 'Fletchinder': 'Medium Slow', 'Talonflame': 'Medium Slow', 'Scatterbug': 'Medium Fast', 'Spewpa': 'Medium Fast', 'Vivillon': 'Medium Fast', 'Litleo': 'Medium Slow', 'Pyroar': 'Medium Slow', 'Flabébé': 'Medium Fast', 'Floette': 'Medium Fast', 'Florges': 'Medium Fast', 'Skiddo': 'Medium Fast', 'Gogoat': 'Medium Fast', 'Pancham': 'Medium Fast', 'Pangoro': 'Medium Fast', 'Furfrou': 'Medium Fast', 'Espurr': 'Medium Fast', 'Meowstic': 'Medium Fast', 'Honedge': 'Medium Fast', 'Doublade': 'Medium Fast', 'Aegislash': 'Medium Fast', 'Spritzee': 'Medium Fast', 'Aromatisse': 'Medium Fast', 'Swirlix': 'Medium Fast', 'Slurpuff': 'Medium Fast', 'Inkay': 'Medium Fast', 'Malamar': 'Medium Fast', 'Binacle': 'Medium Fast', 'Barbaracle': 'Medium Fast', 'Skrelp': 'Medium Fast', 'Dragalge': 'Medium Fast', 'Clauncher': 'Slow', 'Clawitzer': 'Slow', 'Helioptile': 'Medium Fast', 'Heliolisk': 'Medium Fast', 'Tyrunt': 'Medium Fast', 'Tyrantrum': 'Medium Fast', 'Amaura': 'Medium Fast', 'Aurorus': 'Medium Fast', 'Sylveon': 'Medium Fast', 'Hawlucha': 'Medium Fast', 'Dedenne': 'Medium Fast', 'Carbink': 'Slow', 'Goomy': 'Slow', 'Sliggoo': 'Slow', 'Goodra': 'Slow', 'Klefki': 'Fast', 'Phantump': 'Medium Fast', 'Trevenant': 'Medium Fast', 'Pumpkaboo': 'Medium Fast', 'Gourgeist': 'Medium Fast', 'Bergmite': 'Medium Fast', 'Avalugg': 'Medium Fast', 'Noibat': 'Medium Fast', 'Noivern': 'Medium Fast', 'Xerneas': 'Slow', 'Yveltal': 'Slow', 'Zygarde': 'Slow', 'Diancie': 'Slow', 'Hoopa': 'Slow', 'Volcanion': 'Slow'}

# enemy_pokemon = pokemon_train = st.selectbox('Which Pokémon Are You Mainly Going to Be Battling?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi', 'Treecko', 'Grovyle', 'Sceptile', 'Torchic', 'Combusken', 'Blaziken', 'Mudkip', 'Marshtomp', 'Swampert', 'Poochyena', 'Mightyena', 'Zigzagoon', 'Linoone', 'Wurmple', 'Silcoon', 'Beautifly', 'Cascoon', 'Dustox', 'Lotad', 'Lombre', 'Ludicolo', 'Seedot', 'Nuzleaf', 'Shiftry', 'Taillow', 'Swellow', 'Wingull', 'Pelipper', 'Ralts', 'Kirlia', 'Gardevoir', 'Surskit', 'Masquerain', 'Shroomish', 'Breloom', 'Slakoth', 'Vigoroth', 'Slaking', 'Nincada', 'Ninjask', 'Shedinja', 'Whismur', 'Loudred', 'Exploud', 'Makuhita', 'Hariyama', 'Azurill', 'Nosepass', 'Skitty', 'Delcatty', 'Sableye', 'Mawile', 'Aron', 'Lairon', 'Aggron', 'Meditite', 'Medicham', 'Electrike', 'Manectric', 'Plusle', 'Minun', 'Volbeat', 'Illumise', 'Roselia', 'Gulpin', 'Swalot', 'Carvanha', 'Sharpedo', 'Wailmer', 'Wailord', 'Numel', 'Camerupt', 'Torkoal', 'Spoink', 'Grumpig', 'Spinda', 'Trapinch', 'Vibrava', 'Flygon', 'Cacnea', 'Cacturne', 'Swablu', 'Altaria', 'Zangoose', 'Seviper', 'Lunatone', 'Solrock', 'Barboach', 'Whiscash', 'Corphish', 'Crawdaunt', 'Baltoy', 'Claydol', 'Lileep', 'Cradily', 'Anorith', 'Armaldo', 'Feebas', 'Milotic', 'Castform', 'Kecleon', 'Shuppet', 'Banette', 'Duskull', 'Dusclops', 'Tropius', 'Chimecho', 'Absol', 'Wynaut', 'Snorunt', 'Glalie', 'Spheal', 'Sealeo', 'Walrein', 'Clamperl', 'Huntail', 'Gorebyss', 'Relicanth', 'Luvdisc', 'Bagon', 'Shelgon', 'Salamence', 'Beldum', 'Metang', 'Metagross', 'Regirock', 'Regice', 'Registeel', 'Latias', 'Latios', 'Kyogre', 'Groudon', 'Rayquaza', 'Jirachi', 'Deoxys'])
# XP Formulas
def get_xp_fast(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp   
   xp = math.trunc((4*(current_level)**3)/5)
   return xp

def get_xp_med_fast(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp  
   if (current_level == 1):
      xp = 0
      return xp    
   xp = math.trunc((current_level)**3)
   return xp

def get_xp_med_slow(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp
   if (current_level == 1):
      xp = 0
      return xp   
   xp = math.trunc(((6/5)*(current_level)**3)-(15*(current_level)**2)+(100*current_level)-140)
   return xp

def get_xp_slow(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp 
   if (current_level == 1):
      xp = 0
      return xp    
   xp = math.trunc((5*(current_level)**3)/4)
   return xp

def get_xp_erratic(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp   
   if (current_level < 50):
      xp = math.trunc(((current_level**3)*(100 - current_level))/50)
   elif (50 <= current_level < 68):
      xp = math.trunc(((current_level**3)*(150 - current_level))/100)
   elif (68 <= current_level < 98):
      xp = math.trunc(((current_level**3)*math.trunc(((1911 - 10*current_level)/3)))/500)
   elif (98 <= current_level <= 100):
      xp = math.trunc(((current_level**3)*(160-current_level))/100)
   return xp

def get_xp_fluctuating(current_level: int) -> int:
   if (current_level < 0):
      xp = 0
      return xp   
   if (current_level < 15):
      xp = math.trunc(((current_level**3)*(math.trunc(((current_level + 1)/3)) + 24))/50)
   elif (15 <= current_level < 36):
      xp = math.trunc((((current_level**3)*(current_level + 14))/50))
   elif (36 <= current_level <= 100):
      xp = math.trunc((((current_level**3)*(math.trunc((current_level/2)) + 32))/50))
   return xp

#you_care meaning, does user care about xp already in level.
def xp_needed(current_level:int, wanted_level:int, xp_type:str, xp_to_next:int, you_care:bool):
   if you_care == True:
      if xp_type == "Fast":
         xp_needed = (get_xp_fast(wanted_level) - get_xp_fast(current_level+1)) + xp_to_next
      elif xp_type == "Medium Fast":
         xp_needed =(get_xp_med_fast(wanted_level) - get_xp_med_fast(current_level+1)) + xp_to_next
      elif xp_type == "Medium Slow":
         xp_needed =(get_xp_med_slow(wanted_level) - get_xp_med_slow(current_level+1)) + xp_to_next   
      elif xp_type == "Slow":
         xp_needed =(get_xp_slow(wanted_level) - get_xp_slow(current_level+1)) + xp_to_next  
      elif xp_type == "Fluctuating":
         xp_needed =(get_xp_fluctuating(wanted_level) - get_xp_fluctuating(current_level+1)) + xp_to_next    
      elif xp_type == "Erratic":
         xp_needed = (get_xp_erratic(wanted_level) - get_xp_erratic(current_level+1)) + xp_to_next       
   else:
      if xp_type == "Fast":
         xp_needed =(get_xp_fast(wanted_level) - get_xp_fast(current_level))      
      elif xp_type == "Medium Fast":
         xp_needed =(get_xp_med_fast(wanted_level) - get_xp_med_fast(current_level)) 
      elif xp_type == "Medium Slow":
         xp_needed =(get_xp_med_slow(wanted_level) - get_xp_med_slow(current_level)) 
      elif xp_type == "Slow":
         xp_needed =(get_xp_slow(wanted_level) - get_xp_slow(current_level)) 
      elif xp_type == "Fluctuating":
         xp_needed =(get_xp_fluctuating(wanted_level) - get_xp_fluctuating(current_level)) 
      elif xp_type == "Erratic":
         xp_needed =(get_xp_erratic(wanted_level) - get_xp_erratic(current_level))        
   return xp_needed
def gen_six_xp(species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, diff_lang: bool, lucky_egg:bool, past_evo_level:bool, high_friendship:bool, exp_opower:int) -> int:

   if trainer_faint == True:
      trainer_faint_mult = 1.5
   else:
      trainer_faint_mult = 1

   if was_in_battle == False and xp_share_on == True:
      xp_share_mult = 2
   else:
      xp_share_mult = 1

   if ot == False and diff_lang == True:
      ot_mult = 1.7
   elif ot == False:
      ot_mult = 1.5
   else:
      ot_mult = 1
      
   if lucky_egg == True:
      lucky_egg_mult = 1.5
   else:
      lucky_egg_mult = 1
   
   if past_evo_level == True:
      past_evo_level_mult = (4915/4096)
   else:
      past_evo_level_mult = 1
      
   if high_friendship == True:
      high_friendship_mult = 1.2
   else:
      high_friendship_mult = 1
   
   
   if exp_opower == 5 or exp_opower == 4 or exp_opower == 3:
      exp_opower_mult = 2
   elif exp_opower == 2:
      exp_opower_mult = 1.5
   elif exp_opower == 1:
      exp_opower_mult = 1.2
   elif exp_opower == 0:
      exp_opower_mult = 1   
      
   xp_gained_in_battle = math.trunc(((species_base*faint_level)/7)*trainer_faint_mult*(1/xp_share_mult)*ot_mult*lucky_egg_mult*past_evo_level_mult*high_friendship_mult)
   
   if exp_opower != 0:
      xp_gained_in_battle = math.trunc(xp_gained_in_battle*exp_opower_mult)
   return xp_gained_in_battle
def gen_one_xp(species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, lucky_egg:bool, num_of_poke_in_battle:int, num_of_poke_in_party:int):
      if trainer_faint == True:
            trainer_faint_mult = 1.5
      else:
            trainer_faint_mult = 1
      if ot == False:
            ot_mult = 1.5
      else:
            ot_mult = 1
            
      if lucky_egg == True:
            lucky_egg_mult = 1.5
      else:
            lucky_egg_mult = 1
      
      if was_in_battle == False and xp_share_on == True:
            xp_gained_in_battle = math.trunc((((species_base/((num_of_poke_in_party*num_of_poke_in_battle*2)))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            return xp_gained_in_battle
      elif was_in_battle == True and xp_share_on == True:
            
            xp_gained_in_battle = math.trunc((((species_base/(num_of_poke_in_battle*2))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            
            xp_gained_in_battle_exp_all = math.trunc((((species_base/((num_of_poke_in_party*num_of_poke_in_battle*2)))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            
            xp_gained_in_battle = xp_gained_in_battle + xp_gained_in_battle_exp_all
            return xp_gained_in_battle
      else:
            xp_gained_in_battle = math.trunc((((species_base/num_of_poke_in_battle)*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            return xp_gained_in_battle

def gen_two_xp(species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, lucky_egg:bool, num_of_poke_in_battle:int, num_of_poke_with_xp_share:int):
      if trainer_faint == True:
            trainer_faint_mult = 1.5
      else:
            trainer_faint_mult = 1
      if ot == False:
            ot_mult = 1.5
      else:
            ot_mult = 1
            
      if lucky_egg == True:
            lucky_egg_mult = 1.5
      else:
            lucky_egg_mult = 1
      
      if was_in_battle == False and xp_share_on == True:
            xp_gained_in_battle = math.trunc((((species_base/((num_of_poke_with_xp_share*2)))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            return xp_gained_in_battle
      elif was_in_battle == True and xp_share_on == True:
            
            xp_gained_in_battle = math.trunc((((species_base/(num_of_poke_in_battle*2))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            
            xp_gained_in_battle_exp_all = math.trunc((((species_base/((num_of_poke_with_xp_share*2)))*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            
            xp_gained_in_battle = xp_gained_in_battle + xp_gained_in_battle_exp_all
            return xp_gained_in_battle
      else:
            xp_gained_in_battle = math.trunc((((species_base/num_of_poke_in_battle)*faint_level)/7)*trainer_faint_mult*ot_mult*lucky_egg_mult)
            return xp_gained_in_battle

#########################################################################################################################################################################################################



st.image('poke-text-box.png')
which_calc = st.segmented_control('Calculators', ['Gen 1 Battles to a Level', 'Gen 1 Battle Experience', 'Gen 2 Battles to a Level', 'Gen 2 Battle Experience', 'Gen 6 Battles to a Level', 'Gen 6 Battle Experience'])
st.markdown(':green[No Generative AI was used in the creation of these calculators.]')
st.markdown(':green[All Data Comes from Bulbagarden under the Attribution-NonCommercial-ShareAlike 2.5 Generic Deed.]')


if which_calc == 'Gen 1 Battles to a Level':
   xp_to_next = 1
   num_of_poke_in_party = 1
   you_care = False
   trainer_faint = False
   xp_share_on = False
   ot = True
   diff_lang = False
   lucky_egg = False
   num_of_poke_in_battle = 1
   was_in_battle = True
   species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 141, 'Venusaur': 208, 'Charmander': 65, 'Charmeleon': 142, 'Charizard': 209, 'Squirtle': 66, 'Wartortle': 143, 'Blastoise': 210, 'Caterpie': 53, 'Metapod': 72, 'Butterfree': 160, 'Weedle': 52, 'Kakuna': 71, 'Beedrill': 159, 'Pidgey': 55, 'Pidgeotto': 113, 'Pidgeot': 172, 'Rattata': 57, 'Raticate': 116, 'Spearow': 58, 'Fearow': 162, 'Ekans': 62, 'Arbok': 147, 'Pikachu': 82, 'Raichu': 122, 'Sandshrew': 93, 'Sandslash': 163, 'Nidoran♀': 59, 'Nidorina': 117, 'Nidoqueen': 194, 'Nidoran♂': 60, 'Nidorino': 118, 'Nidoking': 195, 'Clefairy': 68, 'Clefable': 129, 'Vulpix': 63, 'Ninetales': 178, 'Jigglypuff': 76, 'Wigglytuff': 109, 'Zubat': 54, 'Golbat': 171, 'Oddish': 78, 'Gloom': 132, 'Vileplume': 184, 'Paras': 70, 'Parasect': 128, 'Venonat': 75, 'Venomoth': 138, 'Diglett': 81, 'Dugtrio': 153, 'Meowth': 69, 'Persian': 148, 'Psyduck': 80, 'Golduck': 174, 'Mankey': 74, 'Primeape': 149, 'Growlithe': 91, 'Arcanine': 213, 'Poliwag': 77, 'Poliwhirl': 131, 'Poliwrath': 185, 'Abra': 73, 'Kadabra': 145, 'Alakazam': 186, 'Machop': 88, 'Machoke': 146, 'Machamp': 193, 'Bellsprout': 84, 'Weepinbell': 151, 'Victreebel': 191, 'Tentacool': 105, 'Tentacruel': 205, 'Geodude': 86, 'Graveler': 134, 'Golem': 177, 'Ponyta': 152, 'Rapidash': 192, 'Slowpoke': 99, 'Slowbro': 164, 'Magnemite': 89, 'Magneton': 161, "Farfetch'd": 94, 'Doduo': 96, 'Dodrio': 158, 'Seel': 100, 'Dewgong': 176, 'Grimer': 90, 'Muk': 157, 'Shellder': 97, 'Cloyster': 203, 'Gastly': 95, 'Haunter': 126, 'Gengar': 190, 'Onix': 108, 'Drowzee': 102, 'Hypno': 165, 'Krabby': 115, 'Kingler': 206, 'Voltorb': 103, 'Electrode': 150, 'Exeggcute': 98, 'Exeggutor': 212, 'Cubone': 87, 'Marowak': 124, 'Hitmonlee': 139, 'Hitmonchan': 140, 'Lickitung': 127, 'Koffing': 114, 'Weezing': 173, 'Rhyhorn': 135, 'Rhydon': 204, 'Chansey': 255, 'Tangela': 166, 'Kangaskhan': 175, 'Horsea': 83, 'Seadra': 155, 'Goldeen': 111, 'Seaking': 170, 'Staryu': 106, 'Starmie': 207, 'Mr. Mime': 136, 'Scyther': 187, 'Jynx': 137, 'Electabuzz': 156, 'Magmar': 167, 'Pinsir': 200, 'Tauros': 211, 'Magikarp': 20, 'Gyarados': 214, 'Lapras': 219, 'Ditto': 61, 'Eevee': 92, 'Vaporeon': 196, 'Jolteon': 197, 'Flareon': 198, 'Porygon': 130, 'Omanyte': 120, 'Omastar': 199, 'Kabuto': 119, 'Kabutops': 201, 'Aerodactyl': 202, 'Snorlax': 154, 'Articuno': 215, 'Zapdos': 216, 'Moltres': 217, 'Dratini': 67, 'Dragonair': 144, 'Dragonite': 218, 'Mewtwo': 220, 'Mew': 64, 'Chikorita': 64, 'Bayleef': 141, 'Meganium': 208, 'Cyndaquil': 65, 'Quilava': 142, 'Typhlosion': 209, 'Totodile': 66, 'Croconaw': 143, 'Feraligatr': 210, 'Sentret': 57, 'Furret': 116, 'Hoothoot': 58, 'Noctowl': 162, 'Ledyba': 54, 'Ledian': 134, 'Spinarak': 54, 'Ariados': 134, 'Crobat': 204, 'Chinchou': 90, 'Lanturn': 156, 'Pichu': 42, 'Cleffa': 37, 'Igglybuff': 39, 'Togepi': 74, 'Togetic': 114, 'Natu': 73, 'Xatu': 171, 'Mareep': 59, 'Flaaffy': 117, 'Ampharos': 194, 'Bellossom': 184, 'Marill': 58, 'Azumarill': 153, 'Sudowoodo': 135, 'Politoed': 185, 'Hoppip': 74, 'Skiploom': 136, 'Jumpluff': 176, 'Aipom': 94, 'Sunkern': 52, 'Sunflora': 146, 'Yanma': 147, 'Wooper': 52, 'Quagsire': 137, 'Espeon': 197, 'Umbreon': 197, 'Murkrow': 107, 'Slowking': 164, 'Misdreavus': 147, 'Unown': 61, 'Wobbuffet': 177, 'Girafarig': 149, 'Pineco': 60, 'Forretress': 118, 'Dunsparce': 75, 'Gligar': 108, 'Steelix': 196, 'Snubbull': 63, 'Granbull': 178, 'Qwilfish': 100, 'Scizor': 200, 'Shuckle': 80, 'Heracross': 200, 'Sneasel': 132, 'Teddiursa': 124, 'Ursaring': 189, 'Slugma': 78, 'Magcargo': 154, 'Swinub': 78, 'Piloswine': 160, 'Corsola': 113, 'Remoraid': 78, 'Octillery': 164, 'Delibird': 183, 'Mantine': 168, 'Skarmory': 168, 'Houndour': 114, 'Houndoom': 204, 'Kingdra': 207, 'Phanpy': 124, 'Donphan': 189, 'Porygon2': 180, 'Stantler': 165, 'Smeargle': 106, 'Tyrogue': 91, 'Hitmontop': 138, 'Smoochum': 87, 'Elekid': 106, 'Magby': 117, 'Miltank': 200, 'Blissey': 255, 'Raikou': 216, 'Entei': 217, 'Suicune': 215, 'Larvitar': 67, 'Pupitar': 144, 'Tyranitar': 218, 'Lugia': 220, 'Ho-Oh': 220, 'Celebi': 64, 'Treecko': 65, 'Grovyle': 141, 'Sceptile': 208, 'Torchic': 65, 'Combusken': 142, 'Blaziken': 209, 'Mudkip': 65, 'Marshtomp': 143, 'Swampert': 210, 'Poochyena': 55, 'Mightyena': 128, 'Zigzagoon': 60, 'Linoone': 128, 'Wurmple': 54, 'Silcoon': 71, 'Beautifly': 161, 'Cascoon': 72, 'Dustox': 160, 'Lotad': 74, 'Lombre': 141, 'Ludicolo': 181, 'Seedot': 74, 'Nuzleaf': 141, 'Shiftry': 181, 'Taillow': 59, 'Swellow': 162, 'Wingull': 64, 'Pelipper': 164, 'Ralts': 70, 'Kirlia': 140, 'Gardevoir': 208, 'Surskit': 63, 'Masquerain': 128, 'Shroomish': 65, 'Breloom': 165, 'Slakoth': 83, 'Vigoroth': 126, 'Slaking': 210, 'Nincada': 65, 'Ninjask': 155, 'Shedinja': 95, 'Whismur': 68, 'Loudred': 126, 'Exploud': 184, 'Makuhita': 87, 'Hariyama': 184, 'Azurill': 33, 'Nosepass': 108, 'Skitty': 65, 'Delcatty': 138, 'Sableye': 98, 'Mawile': 98, 'Aron': 96, 'Lairon': 152, 'Aggron': 205, 'Meditite': 91, 'Medicham': 153, 'Electrike': 104, 'Manectric': 168, 'Plusle': 120, 'Minun': 120, 'Volbeat': 146, 'Illumise': 146, 'Roselia': 152, 'Gulpin': 75, 'Swalot': 168, 'Carvanha': 88, 'Sharpedo': 175, 'Wailmer': 137, 'Wailord': 206, 'Numel': 88, 'Camerupt': 175, 'Torkoal': 161, 'Spoink': 89, 'Grumpig': 164, 'Spinda': 85, 'Trapinch': 73, 'Vibrava': 126, 'Flygon': 197, 'Cacnea': 97, 'Cacturne': 177, 'Swablu': 74, 'Altaria': 188, 'Zangoose': 165, 'Seviper': 165, 'Lunatone': 150, 'Solrock': 150, 'Barboach': 92, 'Whiscash': 158, 'Corphish': 111, 'Crawdaunt': 161, 'Baltoy': 58, 'Claydol': 189, 'Lileep': 121, 'Cradily': 201, 'Anorith': 119, 'Armaldo': 200, 'Feebas': 61, 'Milotic': 213, 'Castform': 145, 'Kecleon': 132, 'Shuppet': 97, 'Banette': 179, 'Duskull': 97, 'Dusclops': 179, 'Tropius': 169, 'Chimecho': 147, 'Absol': 174, 'Wynaut': 44, 'Snorunt': 74, 'Glalie': 187, 'Spheal': 75, 'Sealeo': 128, 'Walrein': 192, 'Clamperl': 142, 'Huntail': 178, 'Gorebyss': 178, 'Relicanth': 198, 'Luvdisc': 110, 'Bagon': 89, 'Shelgon': 144, 'Salamence': 218, 'Beldum': 103, 'Metang': 153, 'Metagross': 210, 'Regirock': 217, 'Regice': 216, 'Registeel': 215, 'Latias': 211, 'Latios': 211, 'Kyogre': 218, 'Groudon': 218, 'Rayquaza': 220, 'Jirachi': 215, 'Deoxys': 215}
   pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew'])    
   current_level = st.text_input(f'What is {pokemon_train}\'s Level?')
   xp_type = xp_types_dict[pokemon_train]
   if (current_level.isdigit() == False) or (int(current_level) < 0) or (int(current_level) > 100):
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 1 will be applied]
            """
        )
        current_level = 1
   else:
        current_level = int(current_level)
    
   wanted_level = st.text_input(f'What Level do You Want to Train {pokemon_train} up to? ')
    
   if str(wanted_level).isdigit() == False or int(wanted_level) < 0 or int(wanted_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 100 will be applied]
            """
        )
        wanted_level = 100
   else:
        wanted_level = int(wanted_level)
   num_of_poke_in_battle = st.text_input('How many Pokemon were used in battle and unfainted?')
   if (num_of_poke_in_battle.isdigit() == False) or (int(num_of_poke_in_battle) < 1) or (int(num_of_poke_in_battle) > 6):
         st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
         )
         num_of_poke_in_battle = 1
   else:
         num_of_poke_in_battle = int(num_of_poke_in_battle)
   enemy_pokemon = pokemon_train = st.selectbox('Which Pokémon Are You Mainly Going to Be Battling?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew'])  
   species_base = species_base_dict[enemy_pokemon]
   faint_level = st.text_input(f"What is the Average Level of the {enemy_pokemon}s you will be Battling?")
    
   if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
   else:
        faint_level = int(faint_level)
    
   if st.segmented_control('Need Help for finding Average Level?', 'Help'):
        st.markdown('You can find this number here: https://bulbapedia.bulbagarden.net/wiki/Kanto_Route_1.')
        st.markdown(':yellow[Go to the route (Scroll to the very bottom of page), find the encounter and it\'s average level.]')
   
   
   if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Is the Exp. All in your Bag?"):
            xp_share_on = True
        if xp_share_on == True:
            num_of_poke_in_party = st.text_input('How many Pokemon are in your party and unfainted?')
            if (num_of_poke_in_party.isdigit() == False) or (int(num_of_poke_in_party) < 1) or (int(num_of_poke_in_party) > 6):
              st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
              )
              num_of_poke_in_party = 1
            else:
              num_of_poke_in_party = int(num_of_poke_in_party)
            
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
        if st.toggle(f"Do you care about any Experience that {pokemon_train} may already have in it\'s current level?"):
            you_care = True
            xp_to_next = st.text_input(f"How much Experience does {pokemon_train} have left in its current level (You can check in {pokemon_train}\'s summary screen.')")
            
            if str(xp_to_next).isdigit() == False or int(xp_to_next) < 0:
                st.markdown(
                    """
                    :red[Enter a Valid Value of Experience or a default of 1 Experience Points left will be applied.]
                    """
                )
                xp_to_next = 1
            else:
                xp_to_next = int(xp_to_next)
   if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
         def how_many_battles(current_level:int, wanted_level:int, xp_type:str, xp_to_next:int, you_care:bool, species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, lucky_egg:bool, num_of_poke_in_battle:int, num_of_poke_in_party:int):
           
            num_of_battles = 0
            xp_need = int(xp_needed(current_level, wanted_level, xp_type, xp_to_next, you_care))
            print(xp_need)
            xp_per_battle = int(gen_one_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_in_party))
            print(xp_per_battle)
            while xp_need > 0:
               num_of_battles += 1
               xp_need = xp_need - xp_per_battle
               print(xp_need)
              
            return num_of_battles
        
         num_of_battle = how_many_battles(current_level, wanted_level, xp_type, xp_to_next, you_care, species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_in_party)
         st.markdown(f'You would need :green[{num_of_battle}] battles to train {pokemon_train}.')


if which_calc == 'Gen 1 Battle Experience':
   xp_per_battle = 0
   xp_to_next = 1
   num_of_poke_in_party = 1
   you_care = False
   trainer_faint = False
   xp_share_on = False
   ot = True
   diff_lang = False
   lucky_egg = False
   num_of_poke_in_battle = 1
   was_in_battle = True
   species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 141, 'Venusaur': 208, 'Charmander': 65, 'Charmeleon': 142, 'Charizard': 209, 'Squirtle': 66, 'Wartortle': 143, 'Blastoise': 210, 'Caterpie': 53, 'Metapod': 72, 'Butterfree': 160, 'Weedle': 52, 'Kakuna': 71, 'Beedrill': 159, 'Pidgey': 55, 'Pidgeotto': 113, 'Pidgeot': 172, 'Rattata': 57, 'Raticate': 116, 'Spearow': 58, 'Fearow': 162, 'Ekans': 62, 'Arbok': 147, 'Pikachu': 82, 'Raichu': 122, 'Sandshrew': 93, 'Sandslash': 163, 'Nidoran♀': 59, 'Nidorina': 117, 'Nidoqueen': 194, 'Nidoran♂': 60, 'Nidorino': 118, 'Nidoking': 195, 'Clefairy': 68, 'Clefable': 129, 'Vulpix': 63, 'Ninetales': 178, 'Jigglypuff': 76, 'Wigglytuff': 109, 'Zubat': 54, 'Golbat': 171, 'Oddish': 78, 'Gloom': 132, 'Vileplume': 184, 'Paras': 70, 'Parasect': 128, 'Venonat': 75, 'Venomoth': 138, 'Diglett': 81, 'Dugtrio': 153, 'Meowth': 69, 'Persian': 148, 'Psyduck': 80, 'Golduck': 174, 'Mankey': 74, 'Primeape': 149, 'Growlithe': 91, 'Arcanine': 213, 'Poliwag': 77, 'Poliwhirl': 131, 'Poliwrath': 185, 'Abra': 73, 'Kadabra': 145, 'Alakazam': 186, 'Machop': 88, 'Machoke': 146, 'Machamp': 193, 'Bellsprout': 84, 'Weepinbell': 151, 'Victreebel': 191, 'Tentacool': 105, 'Tentacruel': 205, 'Geodude': 86, 'Graveler': 134, 'Golem': 177, 'Ponyta': 152, 'Rapidash': 192, 'Slowpoke': 99, 'Slowbro': 164, 'Magnemite': 89, 'Magneton': 161, "Farfetch'd": 94, 'Doduo': 96, 'Dodrio': 158, 'Seel': 100, 'Dewgong': 176, 'Grimer': 90, 'Muk': 157, 'Shellder': 97, 'Cloyster': 203, 'Gastly': 95, 'Haunter': 126, 'Gengar': 190, 'Onix': 108, 'Drowzee': 102, 'Hypno': 165, 'Krabby': 115, 'Kingler': 206, 'Voltorb': 103, 'Electrode': 150, 'Exeggcute': 98, 'Exeggutor': 212, 'Cubone': 87, 'Marowak': 124, 'Hitmonlee': 139, 'Hitmonchan': 140, 'Lickitung': 127, 'Koffing': 114, 'Weezing': 173, 'Rhyhorn': 135, 'Rhydon': 204, 'Chansey': 255, 'Tangela': 166, 'Kangaskhan': 175, 'Horsea': 83, 'Seadra': 155, 'Goldeen': 111, 'Seaking': 170, 'Staryu': 106, 'Starmie': 207, 'Mr. Mime': 136, 'Scyther': 187, 'Jynx': 137, 'Electabuzz': 156, 'Magmar': 167, 'Pinsir': 200, 'Tauros': 211, 'Magikarp': 20, 'Gyarados': 214, 'Lapras': 219, 'Ditto': 61, 'Eevee': 92, 'Vaporeon': 196, 'Jolteon': 197, 'Flareon': 198, 'Porygon': 130, 'Omanyte': 120, 'Omastar': 199, 'Kabuto': 119, 'Kabutops': 201, 'Aerodactyl': 202, 'Snorlax': 154, 'Articuno': 215, 'Zapdos': 216, 'Moltres': 217, 'Dratini': 67, 'Dragonair': 144, 'Dragonite': 218, 'Mewtwo': 220, 'Mew': 64, 'Chikorita': 64, 'Bayleef': 141, 'Meganium': 208, 'Cyndaquil': 65, 'Quilava': 142, 'Typhlosion': 209, 'Totodile': 66, 'Croconaw': 143, 'Feraligatr': 210, 'Sentret': 57, 'Furret': 116, 'Hoothoot': 58, 'Noctowl': 162, 'Ledyba': 54, 'Ledian': 134, 'Spinarak': 54, 'Ariados': 134, 'Crobat': 204, 'Chinchou': 90, 'Lanturn': 156, 'Pichu': 42, 'Cleffa': 37, 'Igglybuff': 39, 'Togepi': 74, 'Togetic': 114, 'Natu': 73, 'Xatu': 171, 'Mareep': 59, 'Flaaffy': 117, 'Ampharos': 194, 'Bellossom': 184, 'Marill': 58, 'Azumarill': 153, 'Sudowoodo': 135, 'Politoed': 185, 'Hoppip': 74, 'Skiploom': 136, 'Jumpluff': 176, 'Aipom': 94, 'Sunkern': 52, 'Sunflora': 146, 'Yanma': 147, 'Wooper': 52, 'Quagsire': 137, 'Espeon': 197, 'Umbreon': 197, 'Murkrow': 107, 'Slowking': 164, 'Misdreavus': 147, 'Unown': 61, 'Wobbuffet': 177, 'Girafarig': 149, 'Pineco': 60, 'Forretress': 118, 'Dunsparce': 75, 'Gligar': 108, 'Steelix': 196, 'Snubbull': 63, 'Granbull': 178, 'Qwilfish': 100, 'Scizor': 200, 'Shuckle': 80, 'Heracross': 200, 'Sneasel': 132, 'Teddiursa': 124, 'Ursaring': 189, 'Slugma': 78, 'Magcargo': 154, 'Swinub': 78, 'Piloswine': 160, 'Corsola': 113, 'Remoraid': 78, 'Octillery': 164, 'Delibird': 183, 'Mantine': 168, 'Skarmory': 168, 'Houndour': 114, 'Houndoom': 204, 'Kingdra': 207, 'Phanpy': 124, 'Donphan': 189, 'Porygon2': 180, 'Stantler': 165, 'Smeargle': 106, 'Tyrogue': 91, 'Hitmontop': 138, 'Smoochum': 87, 'Elekid': 106, 'Magby': 117, 'Miltank': 200, 'Blissey': 255, 'Raikou': 216, 'Entei': 217, 'Suicune': 215, 'Larvitar': 67, 'Pupitar': 144, 'Tyranitar': 218, 'Lugia': 220, 'Ho-Oh': 220, 'Celebi': 64, 'Treecko': 65, 'Grovyle': 141, 'Sceptile': 208, 'Torchic': 65, 'Combusken': 142, 'Blaziken': 209, 'Mudkip': 65, 'Marshtomp': 143, 'Swampert': 210, 'Poochyena': 55, 'Mightyena': 128, 'Zigzagoon': 60, 'Linoone': 128, 'Wurmple': 54, 'Silcoon': 71, 'Beautifly': 161, 'Cascoon': 72, 'Dustox': 160, 'Lotad': 74, 'Lombre': 141, 'Ludicolo': 181, 'Seedot': 74, 'Nuzleaf': 141, 'Shiftry': 181, 'Taillow': 59, 'Swellow': 162, 'Wingull': 64, 'Pelipper': 164, 'Ralts': 70, 'Kirlia': 140, 'Gardevoir': 208, 'Surskit': 63, 'Masquerain': 128, 'Shroomish': 65, 'Breloom': 165, 'Slakoth': 83, 'Vigoroth': 126, 'Slaking': 210, 'Nincada': 65, 'Ninjask': 155, 'Shedinja': 95, 'Whismur': 68, 'Loudred': 126, 'Exploud': 184, 'Makuhita': 87, 'Hariyama': 184, 'Azurill': 33, 'Nosepass': 108, 'Skitty': 65, 'Delcatty': 138, 'Sableye': 98, 'Mawile': 98, 'Aron': 96, 'Lairon': 152, 'Aggron': 205, 'Meditite': 91, 'Medicham': 153, 'Electrike': 104, 'Manectric': 168, 'Plusle': 120, 'Minun': 120, 'Volbeat': 146, 'Illumise': 146, 'Roselia': 152, 'Gulpin': 75, 'Swalot': 168, 'Carvanha': 88, 'Sharpedo': 175, 'Wailmer': 137, 'Wailord': 206, 'Numel': 88, 'Camerupt': 175, 'Torkoal': 161, 'Spoink': 89, 'Grumpig': 164, 'Spinda': 85, 'Trapinch': 73, 'Vibrava': 126, 'Flygon': 197, 'Cacnea': 97, 'Cacturne': 177, 'Swablu': 74, 'Altaria': 188, 'Zangoose': 165, 'Seviper': 165, 'Lunatone': 150, 'Solrock': 150, 'Barboach': 92, 'Whiscash': 158, 'Corphish': 111, 'Crawdaunt': 161, 'Baltoy': 58, 'Claydol': 189, 'Lileep': 121, 'Cradily': 201, 'Anorith': 119, 'Armaldo': 200, 'Feebas': 61, 'Milotic': 213, 'Castform': 145, 'Kecleon': 132, 'Shuppet': 97, 'Banette': 179, 'Duskull': 97, 'Dusclops': 179, 'Tropius': 169, 'Chimecho': 147, 'Absol': 174, 'Wynaut': 44, 'Snorunt': 74, 'Glalie': 187, 'Spheal': 75, 'Sealeo': 128, 'Walrein': 192, 'Clamperl': 142, 'Huntail': 178, 'Gorebyss': 178, 'Relicanth': 198, 'Luvdisc': 110, 'Bagon': 89, 'Shelgon': 144, 'Salamence': 218, 'Beldum': 103, 'Metang': 153, 'Metagross': 210, 'Regirock': 217, 'Regice': 216, 'Registeel': 215, 'Latias': 211, 'Latios': 211, 'Kyogre': 218, 'Groudon': 218, 'Rayquaza': 220, 'Jirachi': 215, 'Deoxys': 215}
   pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew'])    
   
   num_of_poke_in_battle = st.text_input('How many Pokemon were used in battle and unfainted?')
   if (num_of_poke_in_battle.isdigit() == False) or (int(num_of_poke_in_battle) < 1) or (int(num_of_poke_in_battle) > 6):
         st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
         )
         num_of_poke_in_battle = 1
   else:
         num_of_poke_in_battle = int(num_of_poke_in_battle)
   enemy_pokemon = pokemon_train = st.selectbox('Which Pokémon Are You Mainly Going to Be Battling?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew']) 
   species_base = species_base_dict[enemy_pokemon]
   faint_level = st.text_input(f"What is the Average Level of the {enemy_pokemon}s you will be Battling?")
    
   if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
   else:
        faint_level = int(faint_level)
    
   if st.segmented_control('Need Help for finding Average Level?', 'Help'):
        st.markdown('You can find this number here: https://bulbapedia.bulbagarden.net/wiki/Kanto_Route_1.')
        st.markdown(':yellow[Go to the route (Scroll to the very bottom of page), find the encounter and it\'s average level.]')
   
   
   if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Is the Exp. All in your Bag?"):
            xp_share_on = True
        if xp_share_on == True:
            num_of_poke_in_party = st.text_input('How many Pokemon are in your party and unfainted?')
            if (num_of_poke_in_party.isdigit() == False) or (int(num_of_poke_in_party) < 1) or (int(num_of_poke_in_party) > 6):
              st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
              )
              num_of_poke_in_party = 1
            else:
              num_of_poke_in_party = int(num_of_poke_in_party)
            
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
        
   
      
   if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
         xp_per_battle = int(gen_one_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_in_party))
         st.markdown(f'You would get :green[{xp_per_battle}] Experience Points.')

if which_calc == 'Gen 2 Battles to a Level':
   xp_to_next = 1
   num_of_poke_with_xp_share = 1
   you_care = False
   trainer_faint = False
   xp_share_on = False
   ot = True
   diff_lang = False
   lucky_egg = False
   num_of_poke_in_battle = 1
   was_in_battle = True
   species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 141, 'Venusaur': 208, 'Charmander': 65, 'Charmeleon': 142, 'Charizard': 209, 'Squirtle': 66, 'Wartortle': 143, 'Blastoise': 210, 'Caterpie': 53, 'Metapod': 72, 'Butterfree': 160, 'Weedle': 52, 'Kakuna': 71, 'Beedrill': 159, 'Pidgey': 55, 'Pidgeotto': 113, 'Pidgeot': 172, 'Rattata': 57, 'Raticate': 116, 'Spearow': 58, 'Fearow': 162, 'Ekans': 62, 'Arbok': 147, 'Pikachu': 82, 'Raichu': 122, 'Sandshrew': 93, 'Sandslash': 163, 'Nidoran♀': 59, 'Nidorina': 117, 'Nidoqueen': 194, 'Nidoran♂': 60, 'Nidorino': 118, 'Nidoking': 195, 'Clefairy': 68, 'Clefable': 129, 'Vulpix': 63, 'Ninetales': 178, 'Jigglypuff': 76, 'Wigglytuff': 109, 'Zubat': 54, 'Golbat': 171, 'Oddish': 78, 'Gloom': 132, 'Vileplume': 184, 'Paras': 70, 'Parasect': 128, 'Venonat': 75, 'Venomoth': 138, 'Diglett': 81, 'Dugtrio': 153, 'Meowth': 69, 'Persian': 148, 'Psyduck': 80, 'Golduck': 174, 'Mankey': 74, 'Primeape': 149, 'Growlithe': 91, 'Arcanine': 213, 'Poliwag': 77, 'Poliwhirl': 131, 'Poliwrath': 185, 'Abra': 73, 'Kadabra': 145, 'Alakazam': 186, 'Machop': 88, 'Machoke': 146, 'Machamp': 193, 'Bellsprout': 84, 'Weepinbell': 151, 'Victreebel': 191, 'Tentacool': 105, 'Tentacruel': 205, 'Geodude': 86, 'Graveler': 134, 'Golem': 177, 'Ponyta': 152, 'Rapidash': 192, 'Slowpoke': 99, 'Slowbro': 164, 'Magnemite': 89, 'Magneton': 161, "Farfetch'd": 94, 'Doduo': 96, 'Dodrio': 158, 'Seel': 100, 'Dewgong': 176, 'Grimer': 90, 'Muk': 157, 'Shellder': 97, 'Cloyster': 203, 'Gastly': 95, 'Haunter': 126, 'Gengar': 190, 'Onix': 108, 'Drowzee': 102, 'Hypno': 165, 'Krabby': 115, 'Kingler': 206, 'Voltorb': 103, 'Electrode': 150, 'Exeggcute': 98, 'Exeggutor': 212, 'Cubone': 87, 'Marowak': 124, 'Hitmonlee': 139, 'Hitmonchan': 140, 'Lickitung': 127, 'Koffing': 114, 'Weezing': 173, 'Rhyhorn': 135, 'Rhydon': 204, 'Chansey': 255, 'Tangela': 166, 'Kangaskhan': 175, 'Horsea': 83, 'Seadra': 155, 'Goldeen': 111, 'Seaking': 170, 'Staryu': 106, 'Starmie': 207, 'Mr. Mime': 136, 'Scyther': 187, 'Jynx': 137, 'Electabuzz': 156, 'Magmar': 167, 'Pinsir': 200, 'Tauros': 211, 'Magikarp': 20, 'Gyarados': 214, 'Lapras': 219, 'Ditto': 61, 'Eevee': 92, 'Vaporeon': 196, 'Jolteon': 197, 'Flareon': 198, 'Porygon': 130, 'Omanyte': 120, 'Omastar': 199, 'Kabuto': 119, 'Kabutops': 201, 'Aerodactyl': 202, 'Snorlax': 154, 'Articuno': 215, 'Zapdos': 216, 'Moltres': 217, 'Dratini': 67, 'Dragonair': 144, 'Dragonite': 218, 'Mewtwo': 220, 'Mew': 64, 'Chikorita': 64, 'Bayleef': 141, 'Meganium': 208, 'Cyndaquil': 65, 'Quilava': 142, 'Typhlosion': 209, 'Totodile': 66, 'Croconaw': 143, 'Feraligatr': 210, 'Sentret': 57, 'Furret': 116, 'Hoothoot': 58, 'Noctowl': 162, 'Ledyba': 54, 'Ledian': 134, 'Spinarak': 54, 'Ariados': 134, 'Crobat': 204, 'Chinchou': 90, 'Lanturn': 156, 'Pichu': 42, 'Cleffa': 37, 'Igglybuff': 39, 'Togepi': 74, 'Togetic': 114, 'Natu': 73, 'Xatu': 171, 'Mareep': 59, 'Flaaffy': 117, 'Ampharos': 194, 'Bellossom': 184, 'Marill': 58, 'Azumarill': 153, 'Sudowoodo': 135, 'Politoed': 185, 'Hoppip': 74, 'Skiploom': 136, 'Jumpluff': 176, 'Aipom': 94, 'Sunkern': 52, 'Sunflora': 146, 'Yanma': 147, 'Wooper': 52, 'Quagsire': 137, 'Espeon': 197, 'Umbreon': 197, 'Murkrow': 107, 'Slowking': 164, 'Misdreavus': 147, 'Unown': 61, 'Wobbuffet': 177, 'Girafarig': 149, 'Pineco': 60, 'Forretress': 118, 'Dunsparce': 75, 'Gligar': 108, 'Steelix': 196, 'Snubbull': 63, 'Granbull': 178, 'Qwilfish': 100, 'Scizor': 200, 'Shuckle': 80, 'Heracross': 200, 'Sneasel': 132, 'Teddiursa': 124, 'Ursaring': 189, 'Slugma': 78, 'Magcargo': 154, 'Swinub': 78, 'Piloswine': 160, 'Corsola': 113, 'Remoraid': 78, 'Octillery': 164, 'Delibird': 183, 'Mantine': 168, 'Skarmory': 168, 'Houndour': 114, 'Houndoom': 204, 'Kingdra': 207, 'Phanpy': 124, 'Donphan': 189, 'Porygon2': 180, 'Stantler': 165, 'Smeargle': 106, 'Tyrogue': 91, 'Hitmontop': 138, 'Smoochum': 87, 'Elekid': 106, 'Magby': 117, 'Miltank': 200, 'Blissey': 255, 'Raikou': 216, 'Entei': 217, 'Suicune': 215, 'Larvitar': 67, 'Pupitar': 144, 'Tyranitar': 218, 'Lugia': 220, 'Ho-Oh': 220, 'Celebi': 64, 'Treecko': 65, 'Grovyle': 141, 'Sceptile': 208, 'Torchic': 65, 'Combusken': 142, 'Blaziken': 209, 'Mudkip': 65, 'Marshtomp': 143, 'Swampert': 210, 'Poochyena': 55, 'Mightyena': 128, 'Zigzagoon': 60, 'Linoone': 128, 'Wurmple': 54, 'Silcoon': 71, 'Beautifly': 161, 'Cascoon': 72, 'Dustox': 160, 'Lotad': 74, 'Lombre': 141, 'Ludicolo': 181, 'Seedot': 74, 'Nuzleaf': 141, 'Shiftry': 181, 'Taillow': 59, 'Swellow': 162, 'Wingull': 64, 'Pelipper': 164, 'Ralts': 70, 'Kirlia': 140, 'Gardevoir': 208, 'Surskit': 63, 'Masquerain': 128, 'Shroomish': 65, 'Breloom': 165, 'Slakoth': 83, 'Vigoroth': 126, 'Slaking': 210, 'Nincada': 65, 'Ninjask': 155, 'Shedinja': 95, 'Whismur': 68, 'Loudred': 126, 'Exploud': 184, 'Makuhita': 87, 'Hariyama': 184, 'Azurill': 33, 'Nosepass': 108, 'Skitty': 65, 'Delcatty': 138, 'Sableye': 98, 'Mawile': 98, 'Aron': 96, 'Lairon': 152, 'Aggron': 205, 'Meditite': 91, 'Medicham': 153, 'Electrike': 104, 'Manectric': 168, 'Plusle': 120, 'Minun': 120, 'Volbeat': 146, 'Illumise': 146, 'Roselia': 152, 'Gulpin': 75, 'Swalot': 168, 'Carvanha': 88, 'Sharpedo': 175, 'Wailmer': 137, 'Wailord': 206, 'Numel': 88, 'Camerupt': 175, 'Torkoal': 161, 'Spoink': 89, 'Grumpig': 164, 'Spinda': 85, 'Trapinch': 73, 'Vibrava': 126, 'Flygon': 197, 'Cacnea': 97, 'Cacturne': 177, 'Swablu': 74, 'Altaria': 188, 'Zangoose': 165, 'Seviper': 165, 'Lunatone': 150, 'Solrock': 150, 'Barboach': 92, 'Whiscash': 158, 'Corphish': 111, 'Crawdaunt': 161, 'Baltoy': 58, 'Claydol': 189, 'Lileep': 121, 'Cradily': 201, 'Anorith': 119, 'Armaldo': 200, 'Feebas': 61, 'Milotic': 213, 'Castform': 145, 'Kecleon': 132, 'Shuppet': 97, 'Banette': 179, 'Duskull': 97, 'Dusclops': 179, 'Tropius': 169, 'Chimecho': 147, 'Absol': 174, 'Wynaut': 44, 'Snorunt': 74, 'Glalie': 187, 'Spheal': 75, 'Sealeo': 128, 'Walrein': 192, 'Clamperl': 142, 'Huntail': 178, 'Gorebyss': 178, 'Relicanth': 198, 'Luvdisc': 110, 'Bagon': 89, 'Shelgon': 144, 'Salamence': 218, 'Beldum': 103, 'Metang': 153, 'Metagross': 210, 'Regirock': 217, 'Regice': 216, 'Registeel': 215, 'Latias': 211, 'Latios': 211, 'Kyogre': 218, 'Groudon': 218, 'Rayquaza': 220, 'Jirachi': 215, 'Deoxys': 215}
   pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi']) 
   xp_type = xp_types_dict[pokemon_train]
   current_level = st.text_input(f'What is {pokemon_train}\'s Level?')
   
   if (current_level.isdigit() == False) or (int(current_level) < 0) or (int(current_level) > 100):
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 1 will be applied]
            """
        )
        current_level = 1
   else:
        current_level = int(current_level)
    
   wanted_level = st.text_input(f'What Level do You Want to Train {pokemon_train} up to? ')
    
   if str(wanted_level).isdigit() == False or int(wanted_level) < 0 or int(wanted_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 100 will be applied]
            """
        )
        wanted_level = 100
   else:
        wanted_level = int(wanted_level)
   num_of_poke_in_battle = st.text_input('How many Pokemon were used in battle and unfainted?')
   if (num_of_poke_in_battle.isdigit() == False) or (int(num_of_poke_in_battle) < 1) or (int(num_of_poke_in_battle) > 6):
         st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
         )
         num_of_poke_in_battle = 1
   else:
         num_of_poke_in_battle = int(num_of_poke_in_battle)
   enemy_pokemon = pokemon_train = st.selectbox('Which Pokémon Are You Mainly Going to Be Battling?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi'])   
   species_base = species_base_dict[enemy_pokemon]
   faint_level = st.text_input(f"What is the Average Level of the {enemy_pokemon}s you will be Battling?")
    
   if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
   else:
        faint_level = int(faint_level)
    
   if st.segmented_control('Need Help for finding Average Level?', 'Help'):
        st.markdown('You can find this number here: https://bulbapedia.bulbagarden.net/wiki/Johto_Route_29.')
        st.markdown(':yellow[Go to the route (Scroll to the very bottom of page), find the encounter and it\'s average level.]')
   
   
   if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Does at least one pokemon have the exp share?"):
            xp_share_on = True
        if xp_share_on == True:
            num_of_poke_with_xp_share = st.text_input('How many unfainted Pokemon are in your party with the exp share?')
            if (num_of_poke_with_xp_share.isdigit() == False) or (int(num_of_poke_with_xp_share) < 1) or (int(num_of_poke_with_xp_share) > 6):
              st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
              )
              num_of_poke_with_xp_share = 1
            else:
              num_of_poke_with_xp_share = int(num_of_poke_with_xp_share)
            
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
        if st.toggle(f"Do you care about any Experience that {pokemon_train} may already have in it\'s current level?"):
            you_care = True
            xp_to_next = st.text_input(f"How much Experience does {pokemon_train} have left in its current level (You can check in {pokemon_train}\'s summary screen.')")
            
            if str(xp_to_next).isdigit() == False or int(xp_to_next) < 0:
                st.markdown(
                    """
                    :red[Enter a Valid Value of Experience or a default of 1 Experience Points left will be applied.]
                    """
                )
                xp_to_next = 1
            else:
                xp_to_next = int(xp_to_next)
   if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
         def how_many_battles(current_level:int, wanted_level:int, xp_type:str, xp_to_next:int, you_care:bool, species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, lucky_egg:bool, num_of_poke_in_battle:int, num_of_poke_with_xp_share:int):
           
            num_of_battles = 0
            xp_need = int(xp_needed(current_level, wanted_level, xp_type, xp_to_next, you_care))
            print(xp_need)
            xp_per_battle = int(gen_two_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_with_xp_share))
            print(xp_per_battle)
            while xp_need > 0:
               num_of_battles += 1
               xp_need = xp_need - xp_per_battle
               print(xp_need)
              
            return num_of_battles
        
         num_of_battle = how_many_battles(current_level, wanted_level, xp_type, xp_to_next, you_care, species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_with_xp_share)
         st.markdown(f'You would need :green[{num_of_battle}] battles to train {pokemon_train}.')

if which_calc == 'Gen 2 Battle Experience':
   xp_per_battle = 0
   xp_to_next = 1
   num_of_poke_with_xp_share = 1
   you_care = False
   trainer_faint = False
   xp_share_on = False
   ot = True
   diff_lang = False
   lucky_egg = False
   num_of_poke_in_battle = 1
   was_in_battle = True
   species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 141, 'Venusaur': 208, 'Charmander': 65, 'Charmeleon': 142, 'Charizard': 209, 'Squirtle': 66, 'Wartortle': 143, 'Blastoise': 210, 'Caterpie': 53, 'Metapod': 72, 'Butterfree': 160, 'Weedle': 52, 'Kakuna': 71, 'Beedrill': 159, 'Pidgey': 55, 'Pidgeotto': 113, 'Pidgeot': 172, 'Rattata': 57, 'Raticate': 116, 'Spearow': 58, 'Fearow': 162, 'Ekans': 62, 'Arbok': 147, 'Pikachu': 82, 'Raichu': 122, 'Sandshrew': 93, 'Sandslash': 163, 'Nidoran♀': 59, 'Nidorina': 117, 'Nidoqueen': 194, 'Nidoran♂': 60, 'Nidorino': 118, 'Nidoking': 195, 'Clefairy': 68, 'Clefable': 129, 'Vulpix': 63, 'Ninetales': 178, 'Jigglypuff': 76, 'Wigglytuff': 109, 'Zubat': 54, 'Golbat': 171, 'Oddish': 78, 'Gloom': 132, 'Vileplume': 184, 'Paras': 70, 'Parasect': 128, 'Venonat': 75, 'Venomoth': 138, 'Diglett': 81, 'Dugtrio': 153, 'Meowth': 69, 'Persian': 148, 'Psyduck': 80, 'Golduck': 174, 'Mankey': 74, 'Primeape': 149, 'Growlithe': 91, 'Arcanine': 213, 'Poliwag': 77, 'Poliwhirl': 131, 'Poliwrath': 185, 'Abra': 73, 'Kadabra': 145, 'Alakazam': 186, 'Machop': 88, 'Machoke': 146, 'Machamp': 193, 'Bellsprout': 84, 'Weepinbell': 151, 'Victreebel': 191, 'Tentacool': 105, 'Tentacruel': 205, 'Geodude': 86, 'Graveler': 134, 'Golem': 177, 'Ponyta': 152, 'Rapidash': 192, 'Slowpoke': 99, 'Slowbro': 164, 'Magnemite': 89, 'Magneton': 161, "Farfetch'd": 94, 'Doduo': 96, 'Dodrio': 158, 'Seel': 100, 'Dewgong': 176, 'Grimer': 90, 'Muk': 157, 'Shellder': 97, 'Cloyster': 203, 'Gastly': 95, 'Haunter': 126, 'Gengar': 190, 'Onix': 108, 'Drowzee': 102, 'Hypno': 165, 'Krabby': 115, 'Kingler': 206, 'Voltorb': 103, 'Electrode': 150, 'Exeggcute': 98, 'Exeggutor': 212, 'Cubone': 87, 'Marowak': 124, 'Hitmonlee': 139, 'Hitmonchan': 140, 'Lickitung': 127, 'Koffing': 114, 'Weezing': 173, 'Rhyhorn': 135, 'Rhydon': 204, 'Chansey': 255, 'Tangela': 166, 'Kangaskhan': 175, 'Horsea': 83, 'Seadra': 155, 'Goldeen': 111, 'Seaking': 170, 'Staryu': 106, 'Starmie': 207, 'Mr. Mime': 136, 'Scyther': 187, 'Jynx': 137, 'Electabuzz': 156, 'Magmar': 167, 'Pinsir': 200, 'Tauros': 211, 'Magikarp': 20, 'Gyarados': 214, 'Lapras': 219, 'Ditto': 61, 'Eevee': 92, 'Vaporeon': 196, 'Jolteon': 197, 'Flareon': 198, 'Porygon': 130, 'Omanyte': 120, 'Omastar': 199, 'Kabuto': 119, 'Kabutops': 201, 'Aerodactyl': 202, 'Snorlax': 154, 'Articuno': 215, 'Zapdos': 216, 'Moltres': 217, 'Dratini': 67, 'Dragonair': 144, 'Dragonite': 218, 'Mewtwo': 220, 'Mew': 64, 'Chikorita': 64, 'Bayleef': 141, 'Meganium': 208, 'Cyndaquil': 65, 'Quilava': 142, 'Typhlosion': 209, 'Totodile': 66, 'Croconaw': 143, 'Feraligatr': 210, 'Sentret': 57, 'Furret': 116, 'Hoothoot': 58, 'Noctowl': 162, 'Ledyba': 54, 'Ledian': 134, 'Spinarak': 54, 'Ariados': 134, 'Crobat': 204, 'Chinchou': 90, 'Lanturn': 156, 'Pichu': 42, 'Cleffa': 37, 'Igglybuff': 39, 'Togepi': 74, 'Togetic': 114, 'Natu': 73, 'Xatu': 171, 'Mareep': 59, 'Flaaffy': 117, 'Ampharos': 194, 'Bellossom': 184, 'Marill': 58, 'Azumarill': 153, 'Sudowoodo': 135, 'Politoed': 185, 'Hoppip': 74, 'Skiploom': 136, 'Jumpluff': 176, 'Aipom': 94, 'Sunkern': 52, 'Sunflora': 146, 'Yanma': 147, 'Wooper': 52, 'Quagsire': 137, 'Espeon': 197, 'Umbreon': 197, 'Murkrow': 107, 'Slowking': 164, 'Misdreavus': 147, 'Unown': 61, 'Wobbuffet': 177, 'Girafarig': 149, 'Pineco': 60, 'Forretress': 118, 'Dunsparce': 75, 'Gligar': 108, 'Steelix': 196, 'Snubbull': 63, 'Granbull': 178, 'Qwilfish': 100, 'Scizor': 200, 'Shuckle': 80, 'Heracross': 200, 'Sneasel': 132, 'Teddiursa': 124, 'Ursaring': 189, 'Slugma': 78, 'Magcargo': 154, 'Swinub': 78, 'Piloswine': 160, 'Corsola': 113, 'Remoraid': 78, 'Octillery': 164, 'Delibird': 183, 'Mantine': 168, 'Skarmory': 168, 'Houndour': 114, 'Houndoom': 204, 'Kingdra': 207, 'Phanpy': 124, 'Donphan': 189, 'Porygon2': 180, 'Stantler': 165, 'Smeargle': 106, 'Tyrogue': 91, 'Hitmontop': 138, 'Smoochum': 87, 'Elekid': 106, 'Magby': 117, 'Miltank': 200, 'Blissey': 255, 'Raikou': 216, 'Entei': 217, 'Suicune': 215, 'Larvitar': 67, 'Pupitar': 144, 'Tyranitar': 218, 'Lugia': 220, 'Ho-Oh': 220, 'Celebi': 64, 'Treecko': 65, 'Grovyle': 141, 'Sceptile': 208, 'Torchic': 65, 'Combusken': 142, 'Blaziken': 209, 'Mudkip': 65, 'Marshtomp': 143, 'Swampert': 210, 'Poochyena': 55, 'Mightyena': 128, 'Zigzagoon': 60, 'Linoone': 128, 'Wurmple': 54, 'Silcoon': 71, 'Beautifly': 161, 'Cascoon': 72, 'Dustox': 160, 'Lotad': 74, 'Lombre': 141, 'Ludicolo': 181, 'Seedot': 74, 'Nuzleaf': 141, 'Shiftry': 181, 'Taillow': 59, 'Swellow': 162, 'Wingull': 64, 'Pelipper': 164, 'Ralts': 70, 'Kirlia': 140, 'Gardevoir': 208, 'Surskit': 63, 'Masquerain': 128, 'Shroomish': 65, 'Breloom': 165, 'Slakoth': 83, 'Vigoroth': 126, 'Slaking': 210, 'Nincada': 65, 'Ninjask': 155, 'Shedinja': 95, 'Whismur': 68, 'Loudred': 126, 'Exploud': 184, 'Makuhita': 87, 'Hariyama': 184, 'Azurill': 33, 'Nosepass': 108, 'Skitty': 65, 'Delcatty': 138, 'Sableye': 98, 'Mawile': 98, 'Aron': 96, 'Lairon': 152, 'Aggron': 205, 'Meditite': 91, 'Medicham': 153, 'Electrike': 104, 'Manectric': 168, 'Plusle': 120, 'Minun': 120, 'Volbeat': 146, 'Illumise': 146, 'Roselia': 152, 'Gulpin': 75, 'Swalot': 168, 'Carvanha': 88, 'Sharpedo': 175, 'Wailmer': 137, 'Wailord': 206, 'Numel': 88, 'Camerupt': 175, 'Torkoal': 161, 'Spoink': 89, 'Grumpig': 164, 'Spinda': 85, 'Trapinch': 73, 'Vibrava': 126, 'Flygon': 197, 'Cacnea': 97, 'Cacturne': 177, 'Swablu': 74, 'Altaria': 188, 'Zangoose': 165, 'Seviper': 165, 'Lunatone': 150, 'Solrock': 150, 'Barboach': 92, 'Whiscash': 158, 'Corphish': 111, 'Crawdaunt': 161, 'Baltoy': 58, 'Claydol': 189, 'Lileep': 121, 'Cradily': 201, 'Anorith': 119, 'Armaldo': 200, 'Feebas': 61, 'Milotic': 213, 'Castform': 145, 'Kecleon': 132, 'Shuppet': 97, 'Banette': 179, 'Duskull': 97, 'Dusclops': 179, 'Tropius': 169, 'Chimecho': 147, 'Absol': 174, 'Wynaut': 44, 'Snorunt': 74, 'Glalie': 187, 'Spheal': 75, 'Sealeo': 128, 'Walrein': 192, 'Clamperl': 142, 'Huntail': 178, 'Gorebyss': 178, 'Relicanth': 198, 'Luvdisc': 110, 'Bagon': 89, 'Shelgon': 144, 'Salamence': 218, 'Beldum': 103, 'Metang': 153, 'Metagross': 210, 'Regirock': 217, 'Regice': 216, 'Registeel': 215, 'Latias': 211, 'Latios': 211, 'Kyogre': 218, 'Groudon': 218, 'Rayquaza': 220, 'Jirachi': 215, 'Deoxys': 215}
   pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi'])   
   
   num_of_poke_in_battle = st.text_input('How many Pokemon were used in battle and unfainted?')
   if (num_of_poke_in_battle.isdigit() == False) or (int(num_of_poke_in_battle) < 1) or (int(num_of_poke_in_battle) > 6):
         st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
         )
         num_of_poke_in_battle = 1
   else:
         num_of_poke_in_battle = int(num_of_poke_in_battle)
   enemy_pokemon = pokemon_train = st.selectbox('Which Pokémon Are You Mainly Going to Be Battling?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi'])
   faint_level = st.text_input(f"What is the Average Level of the {enemy_pokemon}s you will be Battling?")
   species_base = species_base_dict[enemy_pokemon]
   if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
   else:
        faint_level = int(faint_level)
    
   if st.segmented_control('Need Help for finding Average Level?', 'Help'):
        st.markdown('You can find this number here: https://bulbapedia.bulbagarden.net/wiki/Kanto_Route_1.')
        st.markdown(':yellow[Go to the route (Scroll to the very bottom of page), find the encounter and it\'s average level.]')
   
   
   if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Is the Exp. All in your Bag?"):
            xp_share_on = True
        if xp_share_on == True:
            num_of_poke_with_xp_share = st.text_input('How many unfainted Pokemon are in your party with the exp share?')
            if (num_of_poke_with_xp_share.isdigit() == False) or (int(num_of_poke_with_xp_share) < 1) or (int(num_of_poke_with_xp_share) > 6):
              st.markdown(
               """
               :red[Please Enter a Valid Level or Default of 1 Party Members will be applied]
               """
              )
              num_of_poke_with_xp_share = 1
            else:
              num_of_poke_with_xp_share = int(num_of_poke_with_xp_share)
            
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
        
   
      
   if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
         xp_per_battle = int(gen_two_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, lucky_egg, num_of_poke_in_battle, num_of_poke_with_xp_share))
         st.markdown(f'You would get :green[{xp_per_battle}] Experience Points.')

if which_calc == 'Gen 6 Battles to a Level':
    
    current_level = 2
    xp_to_next = 1
    you_care = False
    trainer_faint = False
    xp_share_on = True
    ot = True
    diff_lang = False
    lucky_egg = False
    past_evo_level = False
    high_friendship = False
    exp_opower_name = 'None'
    exp_opower = 0
    was_in_battle = True
    species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 142, 'Venusaur': 236, 'Mega Venusaur': 281, 'Charmander': 62, 'Charmeleon': 142, 'Charizard': 240, 'Mega Charizard X': 285, 'Mega Charizard Y': 285, 'Squirtle': 63, 'Wartortle': 142, 'Blastoise': 239, 'Mega Blastoise': 284, 'Caterpie': 39, 'Metapod': 72, 'Butterfree': 178, 'Weedle': 39, 'Kakuna': 72, 'Beedrill': 178, 'Mega Beedrill': 223, 'Pidgey': 50, 'Pidgeotto': 122, 'Mega Pidgeot': 261, 'Rattata': 51, 'Raticate': 145, 'Spearow': 52, 'Fearow': 155, 'Ekans': 58, 'Arbok': 153, 'Pikachu': 112, 'Raichu': 218, 'Sandshrew': 60, 'Sandslash': 158, 'Nidoran♀': 55, 'Nidorina': 128, 'Nidoqueen': 227, 'Nidoran♂': 55, 'Nidorino': 128, 'Nidoking': 227, 'Clefairy': 113, 'Clefable': 217, 'Vulpix': 60, 'Ninetales': 177, 'Jigglypuff': 95, 'Wigglytuff': 196, 'Zubat': 49, 'Golbat': 159, 'Oddish': 64, 'Gloom': 138, 'Vileplume': 221, 'Paras': 57, 'Parasect': 142, 'Venonat': 61, 'Venomoth': 158, 'Diglett': 53, 'Dugtrio': 142, 'Meowth': 58, 'Persian': 154, 'Psyduck': 64, 'Golduck': 175, 'Mankey': 61, 'Primeape': 159, 'Growlithe': 70, 'Arcanine': 194, 'Poliwag': 60, 'Poliwhirl': 135, 'Poliwrath': 230, 'Abra': 62, 'Kadabra': 140, 'Alakazam': 225, 'Mega Alakazam': 266, 'Machop': 61, 'Machoke': 142, 'Machamp': 227, 'Bellsprout': 60, 'Weepinbell': 137, 'Victreebel': 221, 'Tentacool': 67, 'Tentacruel': 180, 'Geodude': 60, 'Graveler': 137, 'Golem': 223, 'Ponyta': 82, 'Rapidash': 175, 'Slowpoke': 63, 'Slowbro': 172, 'Mega Slowbro': 207, 'Magnemite': 65, 'Magneton': 163, "Farfetch'd": 123, 'Doduo': 62, 'Dodrio': 161, 'Seel': 65, 'Dewgong': 166, 'Grimer': 65, 'Muk': 175, 'Shellder': 61, 'Cloyster': 184, 'Gastly': 62, 'Haunter': 142, 'Gengar': 225, 'Mega Gengar': 270, 'Onix': 77, 'Drowzee': 66, 'Hypno': 169, 'Krabby': 65, 'Kingler': 166, 'Voltorb': 66, 'Electrode': 168, 'Exeggcute': 65, 'Exeggutor': 182, 'Cubone': 64, 'Marowak': 149, 'Hitmonlee': 159, 'Hitmonchan': 159, 'Lickitung': 77, 'Koffing': 68, 'Weezing': 172, 'Rhyhorn': 69, 'Rhydon': 170, 'Chansey': 395, 'Tangela': 87, 'Kangaskhan': 172, 'Mega Kangaskhan': 207, 'Horsea': 59, 'Seadra': 154, 'Goldeen': 64, 'Seaking': 158, 'Staryu': 68, 'Starmie': 182, 'Mr. Mime': 161, 'Scyther': 100, 'Jynx': 159, 'Electabuzz': 172, 'Magmar': 173, 'Pinsir': 175, 'Mega Pinsir': 210, 'Tauros': 172, 'Magikarp': 40, 'Gyarados': 189, 'Mega Gyarados': 224, 'Lapras': 187, 'Ditto': 101, 'Eevee': 65, 'Vaporeon': 184, 'Jolteon': 184, 'Flareon': 184, 'Porygon': 79, 'Omanyte': 71, 'Omastar': 173, 'Kabuto': 71, 'Kabutops': 173, 'Aerodactyl': 180, 'Mega Aerodactyl': 215, 'Snorlax': 189, 'Articuno': 261, 'Zapdos': 261, 'Moltres': 261, 'Dratini': 60, 'Dragonair': 147, 'Dragonite': 270, 'Mewtwo': 306, 'Mega Mewtwo X': 351, 'Mega Mewtwo Y': 351, 'Mew': 270, 'Chikorita': 64, 'Bayleef': 142, 'Meganium': 236, 'Cyndaquil': 62, 'Quilava': 142, 'Typhlosion': 240, 'Totodile': 63, 'Croconaw': 142, 'Feraligatr': 239, 'Sentret': 43, 'Furret': 145, 'Hoothoot': 52, 'Noctowl': 155, 'Ledyba': 53, 'Ledian': 137, 'Spinarak': 50, 'Ariados': 137, 'Crobat': 241, 'Chinchou': 66, 'Lanturn': 161, 'Pichu': 41, 'Cleffa': 44, 'Igglybuff': 42, 'Togepi': 49, 'Togetic': 142, 'Natu': 64, 'Xatu': 165, 'Mareep': 56, 'Flaaffy': 128, 'Ampharos': 230, 'Mega Ampharos': 275, 'Bellossom': 221, 'Marill': 88, 'Azumarill': 189, 'Sudowoodo': 144, 'Politoed': 225, 'Hoppip': 50, 'Skiploom': 119, 'Jumpluff': 207, 'Aipom': 72, 'Sunkern': 36, 'Sunflora': 149, 'Yanma': 78, 'Wooper': 42, 'Quagsire': 151, 'Espeon': 184, 'Umbreon': 184, 'Murkrow': 81, 'Slowking': 172, 'Misdreavus': 87, 'Unown': 118, 'Wobbuffet': 142, 'Girafarig': 159, 'Pineco': 58, 'Forretress': 163, 'Dunsparce': 145, 'Gligar': 86, 'Steelix': 179, 'Mega Steelix': 214, 'Snubbull': 60, 'Granbull': 158, 'Qwilfish': 86, 'Scizor': 175, 'Mega Scizor': 210, 'Shuckle': 177, 'Heracross': 175, 'Mega Heracross': 210, 'Sneasel': 86, 'Teddiursa': 66, 'Ursaring': 175, 'Slugma': 50, 'Magcargo': 144, 'Swinub': 50, 'Piloswine': 158, 'Corsola': 133, 'Remoraid': 60, 'Octillery': 168, 'Delibird': 116, 'Mantine': 163, 'Skarmory': 163, 'Houndour': 66, 'Houndoom': 175, 'Mega Houndoom': 210, 'Kingdra': 243, 'Phanpy': 66, 'Donphan': 175, 'Porygon2': 180, 'Stantler': 163, 'Smeargle': 88, 'Tyrogue': 42, 'Hitmontop': 159, 'Smoochum': 61, 'Elekid': 72, 'Magby': 73, 'Miltank': 172, 'Blissey': 608, 'Raikou': 261, 'Entei': 261, 'Suicune': 261, 'Larvitar': 60, 'Pupitar': 144, 'Tyranitar': 270, 'Mega Tyranitar': 315, 'Lugia': 306, 'Ho-Oh': 306, 'Celebi': 270, 'Treecko': 62, 'Grovyle': 142, 'Sceptile': 239, 'Mega Sceptile': 284, 'Torchic': 62, 'Combusken': 142, 'Blaziken': 239, 'Mega Blaziken': 284, 'Mudkip': 62, 'Marshtomp': 142, 'Swampert': 241, 'Mega Swampert': 286, 'Poochyena': 44, 'Mightyena': 147, 'Zigzagoon': 48, 'Linoone': 147, 'Wurmple': 39, 'Silcoon': 72, 'Beautifly': 178, 'Cascoon': 41, 'Dustox': 135, 'Lotad': 44, 'Lombre': 119, 'Ludicolo': 216, 'Seedot': 44, 'Nuzleaf': 119, 'Shiftry': 216, 'Taillow': 54, 'Swellow': 151, 'Wingull': 54, 'Pelipper': 151, 'Ralts': 40, 'Kirlia': 97, 'Gardevoir': 233, 'Mega Gardevoir': 278, 'Surskit': 54, 'Masquerain': 145, 'Shroomish': 59, 'Breloom': 161, 'Slakoth': 56, 'Vigoroth': 154, 'Slaking': 252, 'Nincada': 53, 'Ninjask': 160, 'Shedinja': 83, 'Whismur': 48, 'Loudred': 126, 'Exploud': 221, 'Makuhita': 47, 'Hariyama': 166, 'Azurill': 38, 'Nosepass': 75, 'Skitty': 52, 'Delcatty': 133, 'Sableye': 133, 'Mega Sableye': 168, 'Mawile': 133, 'Mega Mawile': 168, 'Aron': 66, 'Lairon': 151, 'Aggron': 239, 'Mega Aggron': 284, 'Meditite': 56, 'Medicham': 144, 'Mega Medicham': 179, 'Electrike': 59, 'Manectric': 166, 'Mega Manectric': 201, 'Plusle': 142, 'Minun': 142, 'Volbeat': 140, 'Illumise': 140, 'Roselia': 140, 'Gulpin': 60, 'Swalot': 163, 'Carvanha': 61, 'Sharpedo': 161, 'Mega Sharpedo': 196, 'Wailmer': 80, 'Wailord': 175, 'Numel': 61, 'Camerupt': 161, 'Mega Camerupt': 196, 'Torkoal': 165, 'Spoink': 66, 'Grumpig': 165, 'Spinda': 126, 'Trapinch': 58, 'Vibrava': 119, 'Flygon': 234, 'Cacnea': 67, 'Cacturne': 166, 'Swablu': 62, 'Altaria': 172, 'Mega Altaria': 207, 'Zangoose': 160, 'Seviper': 160, 'Lunatone': 154, 'Solrock': 154, 'Barboach': 58, 'Whiscash': 164, 'Corphish': 62, 'Crawdaunt': 164, 'Baltoy': 60, 'Claydol': 175, 'Lileep': 71, 'Cradily': 173, 'Anorith': 71, 'Armaldo': 173, 'Feebas': 40, 'Milotic': 189, 'Castform': 147, 'Kecleon': 154, 'Shuppet': 59, 'Banette': 159, 'Mega Banette': 194, 'Duskull': 59, 'Dusclops': 159, 'Tropius': 161, 'Chimecho': 149, 'Absol': 163, 'Mega Absol': 198, 'Wynaut': 52, 'Snorunt': 60, 'Glalie': 168, 'Mega Glalie': 203, 'Spheal': 58, 'Sealeo': 144, 'Walrein': 239, 'Clamperl': 69, 'Huntail': 170, 'Gorebyss': 170, 'Relicanth': 170, 'Luvdisc': 116, 'Bagon': 60, 'Shelgon': 147, 'Salamence': 270, 'Mega Salamence': 315, 'Beldum': 60, 'Metang': 147, 'Metagross': 270, 'Mega Metagross': 315, 'Regirock': 261, 'Regice': 261, 'Registeel': 261, 'Latias': 270, 'Mega Latias': 315, 'Latios': 270, 'Mega Latios': 315, 'Kyogre': 302, 'Kyogre Primal Reversion': 347, 'Groudon': 302, 'Groudon Primal Reversion': 347, 'Rayquaza': 306, 'Mega Rayquaza': 351, 'Jirachi': 270, 'Deoxys': 270, 'Turtwig': 64, 'Grotle': 142, 'Torterra': 236, 'Chimchar': 62, 'Monferno': 142, 'Infernape': 240, 'Piplup': 63, 'Prinplup': 142, 'Empoleon': 239, 'Starly': 49, 'Staravia': 119, 'Staraptor': 218, 'Bidoof': 50, 'Bibarel': 144, 'Kricketot': 39, 'Kricketune': 134, 'Shinx': 53, 'Luxio': 127, 'Luxray': 235, 'Budew': 56, 'Roserade': 232, 'Cranidos': 70, 'Rampardos': 173, 'Shieldon': 70, 'Bastiodon': 173, 'Burmy': 45, 'Wormadam': 148, 'Mothim': 148, 'Combee': 49, 'Vespiquen': 166, 'Pachirisu': 142, 'Buizel': 66, 'Floatzel': 173, 'Cherubi': 55, 'Cherrim': 158, 'Shellos': 65, 'Gastrodon': 166, 'Ambipom': 169, 'Drifloon': 70, 'Drifblim': 174, 'Buneary': 70, 'Lopunny': 168, 'Mega Lopunny': 203, 'Mismagius': 173, 'Honchkrow': 177, 'Glameow': 62, 'Purugly': 158, 'Chingling': 57, 'Stunky': 66, 'Skuntank': 168, 'Bronzor': 60, 'Bronzong': 175, 'Bonsly': 58, 'Mime Jr.': 62, 'Happiny': 110, 'Chatot': 144, 'Spiritomb': 170, 'Gible': 60, 'Gabite': 144, 'Garchomp': 270, 'Mega Garchomp': 315, 'Munchlax': 78, 'Riolu': 57, 'Lucario': 184, 'Mega Lucario': 219, 'Hippopotas': 66, 'Hippowdon': 184, 'Skorupi': 66, 'Drapion': 175, 'Croagunk': 60, 'Toxicroak': 172, 'Carnivine': 159, 'Finneon': 66, 'Lumineon': 161, 'Mantyke': 69, 'Snover': 67, 'Abomasnow': 173, 'Mega Abomasnow': 208, 'Weavile': 179, 'Magnezone': 241, 'Lickilicky': 180, 'Rhyperior': 241, 'Tangrowth': 187, 'Electivire': 243, 'Magmortar': 243, 'Togekiss': 245, 'Yanmega': 180, 'Leafeon': 184, 'Glaceon': 184, 'Gliscor': 179, 'Mamoswine': 239, 'Porygon-Z': 241, 'Gallade': 233, 'Mega Gallade': 278, 'Probopass': 184, 'Dusknoir': 236, 'Froslass': 168, 'Rotom': 154, 'Alt Rotom': 182, 'Uxie': 261, 'Mesprit': 261, 'Azelf': 261, 'Dialga': 306, 'Palkia': 306, 'Heatran': 270, 'Regigigas': 302, 'Giratina': 306, 'Cresselia': 270, 'Phione': 216, 'Manaphy': 270, 'Darkrai': 270, 'Shaymin': 270, 'Arceus': 324, 'Victini': 270, 'Snivy': 62, 'Servine': 145, 'Serperior': 238, 'Tepig': 62, 'Pignite': 146, 'Emboar': 238, 'Oshawott': 62, 'Dewott': 145, 'Samurott': 238, 'Patrat': 51, 'Watchog': 147, 'Lillipup': 55, 'Herdier': 130, 'Stoutland': 225, 'Purrloin': 56, 'Liepard': 156, 'Pansage': 63, 'Simisage': 174, 'Pansear': 63, 'Simisear': 174, 'Panpour': 63, 'Simipour': 174, 'Munna': 58, 'Musharna': 170, 'Pidove': 53, 'Tranquill': 125, 'Unfezant': 220, 'Blitzle': 59, 'Zebstrika': 174, 'Roggenrola': 56, 'Boldore': 137, 'Gigalith': 232, 'Woobat': 63, 'Swoobat': 149, 'Drilbur': 66, 'Excadrill': 178, 'Audino': 390, 'Mega Audino': 425, 'Gurdurr': 142, 'Conkeldurr': 227, 'Tympole': 59, 'Palpitoad': 134, 'Seismitoad': 229, 'Throh': 163, 'Sawk': 163, 'Sewaddle': 62, 'Swadloon': 133, 'Leavanny': 225, 'Venipede': 52, 'Whirlipede': 126, 'Scolipede': 218, 'Cottonee': 56, 'Whimsicott': 168, 'Petilil': 56, 'Lilligant': 168, 'Basculin': 161, 'Sandile': 58, 'Krokorok': 123, 'Krookodile': 234, 'Darumaka': 63, 'Darmanitan Standard Mode': 168, 'Darmanitan Zen Mode': 189, 'Maractus': 161, 'Dwebble': 65, 'Crustle': 166, 'Scraggy': 70, 'Scrafty': 171, 'Sigilyph': 172, 'Yamask': 61, 'Cofagrigus': 169, 'Tirtouga': 71, 'Carracosta': 173, 'Archen': 71, 'Archeops': 177, 'Trubbish': 66, 'Garbodor': 166, 'Zorua': 66, 'Zoroark': 179, 'Minccino': 60, 'Cinccino': 165, 'Gothita': 58, 'Gothorita': 137, 'Gothitelle': 221, 'Solosis': 58, 'Duosion': 130, 'Reuniclus': 221, 'Ducklett': 61, 'Swanna': 166, 'Vanillite': 61, 'Vanillish': 138, 'Vanilluxe': 241, 'Deerling': 67, 'Sawsbuck': 166, 'Emolga': 150, 'Karrablast': 63, 'Escavalier': 173, 'Foongus': 59, 'Amoonguss': 162, 'Frillish': 67, 'Jellicent': 168, 'Alomomola': 165, 'Joltik': 64, 'Galvantula': 165, 'Ferroseed': 61, 'Ferrothorn': 171, 'Klink': 60, 'Klang': 154, 'Klinklang': 234, 'Tynamo': 55, 'Eelektrik': 142, 'Eelektross': 232, 'Elgyem': 67, 'Beheeyem': 170, 'Litwick': 55, 'Lampent': 130, 'Chandelure': 234, 'Axew': 64, 'Fraxure': 144, 'Haxorus': 243, 'Cubchoo': 61, 'Beartic': 170, 'Cryogonal': 170, 'Shelmet': 61, 'Accelgor': 173, 'Stunfisk': 165, 'Mienfoo': 70, 'Mienshao': 179, 'Druddigon': 170, 'Golett': 61, 'Golurk': 169, 'Pawniard': 68, 'Bisharp': 172, 'Bouffalant': 172, 'Rufflet': 70, 'Braviary': 179, 'Vullaby': 74, 'Mandibuzz': 179, 'Heatmor': 169, 'Durant': 169, 'Deino': 60, 'Zweilous': 147, 'Hydreigon': 270, 'Larvesta': 72, 'Volcarona': 248, 'Cobalion': 261, 'Terrakion': 261, 'Virizion': 261, 'Tornadus': 261, 'Thundurus': 261, 'Reshiram': 306, 'Zekrom': 306, 'Landorus': 270, 'Kyurem': 297, 'Kyurem Alt': 315, 'Keldeo': 261, 'Meloetta': 270, 'Genesect': 270, 'Chespin': 63, 'Quilladin': 142, 'Chesnaught': 239, 'Fennekin': 61, 'Braixen': 143, 'Delphox': 240, 'Froakie': 63, 'Frogadier': 142, 'Greninja': 239, 'Bunnelby': 47, 'Diggersby': 148, 'Fletchling': 56, 'Fletchinder': 134, 'Talonflame': 175, 'Scatterbug': 40, 'Spewpa': 75, 'Vivillon': 185, 'Litleo': 74, 'Pyroar': 177, 'Flab b ': 61, 'Floette': 130, 'Floette Eternal Flower': 243, 'Florges': 248, 'Skiddo': 70, 'Gogoat': 186, 'Pancham': 70, 'Pangoro': 173, 'Furfrou': 165, 'Espurr': 71, 'Meowstic': 163, 'Honedge': 65, 'Doublade': 157, 'Aegislash': 234, 'Spritzee': 68, 'Aromatisse': 162, 'Swirlix': 68, 'Slurpuff': 168, 'Inkay': 58, 'Malamar': 169, 'Binacle': 61, 'Barbaracle': 175, 'Skrelp': 64, 'Dragalge': 173, 'Clauncher': 66, 'Clawitzer': 100, 'Helioptile': 58, 'Heliolisk': 168, 'Tyrunt': 72, 'Tyrantrum': 182, 'Amaura': 72, 'Aurorus': 104, 'Sylveon': 184, 'Hawlucha': 175, 'Dedenne': 151, 'Carbink': 100, 'Goomy': 60, 'Sliggoo': 158, 'Goodra': 270, 'Klefki': 165, 'Phantump': 62, 'Trevenant': 166, 'Pumpkaboo': 67, 'Gourgeist': 173, 'Bergmite': 61, 'Avalugg': 180, 'Noibat': 49, 'Noivern': 187, 'Xerneas': 306, 'Yveltal': 306, 'Zygarde': 270, 'Diancie': 270, 'Mega Diancie': 315, 'Hoopa Confined': 270, 'Hoopa Unbound': 306, 'Volcanion': 270}
    
    
    st.title("Pokémon Gen 6 (XY and ORAS) Number of Battles to Any Level Calculator")
    game = st.selectbox('Which Game Are You Playing In?', ['XY', 'Omega Ruby and Alpha Sapphire'])

    pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi', 'Treecko', 'Grovyle', 'Sceptile', 'Torchic', 'Combusken', 'Blaziken', 'Mudkip', 'Marshtomp', 'Swampert', 'Poochyena', 'Mightyena', 'Zigzagoon', 'Linoone', 'Wurmple', 'Silcoon', 'Beautifly', 'Cascoon', 'Dustox', 'Lotad', 'Lombre', 'Ludicolo', 'Seedot', 'Nuzleaf', 'Shiftry', 'Taillow', 'Swellow', 'Wingull', 'Pelipper', 'Ralts', 'Kirlia', 'Gardevoir', 'Surskit', 'Masquerain', 'Shroomish', 'Breloom', 'Slakoth', 'Vigoroth', 'Slaking', 'Nincada', 'Ninjask', 'Shedinja', 'Whismur', 'Loudred', 'Exploud', 'Makuhita', 'Hariyama', 'Azurill', 'Nosepass', 'Skitty', 'Delcatty', 'Sableye', 'Mawile', 'Aron', 'Lairon', 'Aggron', 'Meditite', 'Medicham', 'Electrike', 'Manectric', 'Plusle', 'Minun', 'Volbeat', 'Illumise', 'Roselia', 'Gulpin', 'Swalot', 'Carvanha', 'Sharpedo', 'Wailmer', 'Wailord', 'Numel', 'Camerupt', 'Torkoal', 'Spoink', 'Grumpig', 'Spinda', 'Trapinch', 'Vibrava', 'Flygon', 'Cacnea', 'Cacturne', 'Swablu', 'Altaria', 'Zangoose', 'Seviper', 'Lunatone', 'Solrock', 'Barboach', 'Whiscash', 'Corphish', 'Crawdaunt', 'Baltoy', 'Claydol', 'Lileep', 'Cradily', 'Anorith', 'Armaldo', 'Feebas', 'Milotic', 'Castform', 'Kecleon', 'Shuppet', 'Banette', 'Duskull', 'Dusclops', 'Tropius', 'Chimecho', 'Absol', 'Wynaut', 'Snorunt', 'Glalie', 'Spheal', 'Sealeo', 'Walrein', 'Clamperl', 'Huntail', 'Gorebyss', 'Relicanth', 'Luvdisc', 'Bagon', 'Shelgon', 'Salamence', 'Beldum', 'Metang', 'Metagross', 'Regirock', 'Regice', 'Registeel', 'Latias', 'Latios', 'Kyogre', 'Groudon', 'Rayquaza', 'Jirachi', 'Deoxys', 'Turtwig', 'Grotle', 'Torterra', 'Chimchar', 'Monferno', 'Infernape', 'Piplup', 'Prinplup', 'Empoleon', 'Starly', 'Staravia', 'Staraptor', 'Bidoof', 'Bibarel', 'Kricketot', 'Kricketune', 'Shinx', 'Luxio', 'Luxray', 'Budew', 'Roserade', 'Cranidos', 'Rampardos', 'Shieldon', 'Bastiodon', 'Burmy', 'Wormadam', 'Mothim', 'Combee', 'Vespiquen', 'Pachirisu', 'Buizel', 'Floatzel', 'Cherubi', 'Cherrim', 'Shellos', 'Gastrodon', 'Ambipom', 'Drifloon', 'Drifblim', 'Buneary', 'Lopunny', 'Mismagius', 'Honchkrow', 'Glameow', 'Purugly', 'Chingling', 'Stunky', 'Skuntank', 'Bronzor', 'Bronzong', 'Bonsly', 'Mime Jr.', 'Happiny', 'Chatot', 'Spiritomb', 'Gible', 'Gabite', 'Garchomp', 'Munchlax', 'Riolu', 'Lucario', 'Hippopotas', 'Hippowdon', 'Skorupi', 'Drapion', 'Croagunk', 'Toxicroak', 'Carnivine', 'Finneon', 'Lumineon', 'Mantyke', 'Snover', 'Abomasnow', 'Weavile', 'Magnezone', 'Lickilicky', 'Rhyperior', 'Tangrowth', 'Electivire', 'Magmortar', 'Togekiss', 'Yanmega', 'Leafeon', 'Glaceon', 'Gliscor', 'Mamoswine', 'Porygon-Z', 'Gallade', 'Probopass', 'Dusknoir', 'Froslass', 'Rotom', 'Uxie', 'Mesprit', 'Azelf', 'Dialga', 'Palkia', 'Heatran', 'Regigigas', 'Giratina', 'Cresselia', 'Phione', 'Manaphy', 'Darkrai', 'Shaymin', 'Arceus', 'Victini', 'Snivy', 'Servine', 'Serperior', 'Tepig', 'Pignite', 'Emboar', 'Oshawott', 'Dewott', 'Samurott', 'Patrat', 'Watchog', 'Lillipup', 'Herdier', 'Stoutland', 'Purrloin', 'Liepard', 'Pansage', 'Simisage', 'Pansear', 'Simisear', 'Panpour', 'Simipour', 'Munna', 'Musharna', 'Pidove', 'Tranquill', 'Unfezant', 'Blitzle', 'Zebstrika', 'Roggenrola', 'Boldore', 'Gigalith', 'Woobat', 'Swoobat', 'Drilbur', 'Excadrill', 'Audino', 'Timburr', 'Gurdurr', 'Conkeldurr', 'Tympole', 'Palpitoad', 'Seismitoad', 'Throh', 'Sawk', 'Sewaddle', 'Swadloon', 'Leavanny', 'Venipede', 'Whirlipede', 'Scolipede', 'Cottonee', 'Whimsicott', 'Petilil', 'Lilligant', 'Basculin', 'Sandile', 'Krokorok', 'Krookodile', 'Darumaka', 'Darmanitan', 'Maractus', 'Dwebble', 'Crustle', 'Scraggy', 'Scrafty', 'Sigilyph', 'Yamask', 'Cofagrigus', 'Tirtouga', 'Carracosta', 'Archen', 'Archeops', 'Trubbish', 'Garbodor', 'Zorua', 'Zoroark', 'Minccino', 'Cinccino', 'Gothita', 'Gothorita', 'Gothitelle', 'Solosis', 'Duosion', 'Reuniclus', 'Ducklett', 'Swanna', 'Vanillite', 'Vanillish', 'Vanilluxe', 'Deerling', 'Sawsbuck', 'Emolga', 'Karrablast', 'Escavalier', 'Foongus', 'Amoonguss', 'Frillish', 'Jellicent', 'Alomomola', 'Joltik', 'Galvantula', 'Ferroseed', 'Ferrothorn', 'Klink', 'Klang', 'Klinklang', 'Tynamo', 'Eelektrik', 'Eelektross', 'Elgyem', 'Beheeyem', 'Litwick', 'Lampent', 'Chandelure', 'Axew', 'Fraxure', 'Haxorus', 'Cubchoo', 'Beartic', 'Cryogonal', 'Shelmet', 'Accelgor', 'Stunfisk', 'Mienfoo', 'Mienshao', 'Druddigon', 'Golett', 'Golurk', 'Pawniard', 'Bisharp', 'Bouffalant', 'Rufflet', 'Braviary', 'Vullaby', 'Mandibuzz', 'Heatmor', 'Durant', 'Deino', 'Zweilous', 'Hydreigon', 'Larvesta', 'Volcarona', 'Cobalion', 'Terrakion', 'Virizion', 'Tornadus', 'Thundurus', 'Reshiram', 'Zekrom', 'Landorus', 'Kyurem', 'Keldeo', 'Meloetta', 'Genesect', 'Chespin', 'Quilladin', 'Chesnaught', 'Fennekin', 'Braixen', 'Delphox', 'Froakie', 'Frogadier', 'Greninja', 'Bunnelby', 'Diggersby', 'Fletchling', 'Fletchinder', 'Talonflame', 'Scatterbug', 'Spewpa', 'Vivillon', 'Litleo', 'Pyroar', 'Flabébé', 'Floette', 'Florges', 'Skiddo', 'Gogoat', 'Pancham', 'Pangoro', 'Furfrou', 'Espurr', 'Meowstic', 'Honedge', 'Doublade', 'Aegislash', 'Spritzee', 'Aromatisse', 'Swirlix', 'Slurpuff', 'Inkay', 'Malamar', 'Binacle', 'Barbaracle', 'Skrelp', 'Dragalge', 'Clauncher', 'Clawitzer', 'Helioptile', 'Heliolisk', 'Tyrunt', 'Tyrantrum', 'Amaura', 'Aurorus', 'Sylveon', 'Hawlucha', 'Dedenne', 'Carbink', 'Goomy', 'Sliggoo', 'Goodra', 'Klefki', 'Phantump', 'Trevenant', 'Pumpkaboo', 'Gourgeist', 'Bergmite', 'Avalugg', 'Noibat', 'Noivern', 'Xerneas', 'Yveltal', 'Zygarde', 'Diancie', 'Hoopa', 'Volcanion'] )
    xp_type = xp_types_dict[pokemon_train]

    current_level = st.text_input(f'What is {pokemon_train}\'s Level?')
    
    if (current_level.isdigit() == False) or (int(current_level) < 0) or (int(current_level) > 100):
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 1 will be applied]
            """
        )
        current_level = 1
    else:
        current_level = int(current_level)
    
    wanted_level = st.text_input(f'What Level do You Want to Train {pokemon_train} up to? ')
    
    if str(wanted_level).isdigit() == False or int(wanted_level) < 0 or int(wanted_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 100 will be applied]
            """
        )
        wanted_level = 100
    else:
        wanted_level = int(wanted_level)
    
    enemy_pokemon = st.selectbox("Which Pokémon Are You Mainly Going to Be Battling?", ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi', 'Treecko', 'Grovyle', 'Sceptile', 'Torchic', 'Combusken', 'Blaziken', 'Mudkip', 'Marshtomp', 'Swampert', 'Poochyena', 'Mightyena', 'Zigzagoon', 'Linoone', 'Wurmple', 'Silcoon', 'Beautifly', 'Cascoon', 'Dustox', 'Lotad', 'Lombre', 'Ludicolo', 'Seedot', 'Nuzleaf', 'Shiftry', 'Taillow', 'Swellow', 'Wingull', 'Pelipper', 'Ralts', 'Kirlia', 'Gardevoir', 'Surskit', 'Masquerain', 'Shroomish', 'Breloom', 'Slakoth', 'Vigoroth', 'Slaking', 'Nincada', 'Ninjask', 'Shedinja', 'Whismur', 'Loudred', 'Exploud', 'Makuhita', 'Hariyama', 'Azurill', 'Nosepass', 'Skitty', 'Delcatty', 'Sableye', 'Mawile', 'Aron', 'Lairon', 'Aggron', 'Meditite', 'Medicham', 'Electrike', 'Manectric', 'Plusle', 'Minun', 'Volbeat', 'Illumise', 'Roselia', 'Gulpin', 'Swalot', 'Carvanha', 'Sharpedo', 'Wailmer', 'Wailord', 'Numel', 'Camerupt', 'Torkoal', 'Spoink', 'Grumpig', 'Spinda', 'Trapinch', 'Vibrava', 'Flygon', 'Cacnea', 'Cacturne', 'Swablu', 'Altaria', 'Zangoose', 'Seviper', 'Lunatone', 'Solrock', 'Barboach', 'Whiscash', 'Corphish', 'Crawdaunt', 'Baltoy', 'Claydol', 'Lileep', 'Cradily', 'Anorith', 'Armaldo', 'Feebas', 'Milotic', 'Castform', 'Kecleon', 'Shuppet', 'Banette', 'Duskull', 'Dusclops', 'Tropius', 'Chimecho', 'Absol', 'Wynaut', 'Snorunt', 'Glalie', 'Spheal', 'Sealeo', 'Walrein', 'Clamperl', 'Huntail', 'Gorebyss', 'Relicanth', 'Luvdisc', 'Bagon', 'Shelgon', 'Salamence', 'Beldum', 'Metang', 'Metagross', 'Regirock', 'Regice', 'Registeel', 'Latias', 'Latios', 'Kyogre', 'Groudon', 'Rayquaza', 'Jirachi', 'Deoxys', 'Turtwig', 'Grotle', 'Torterra', 'Chimchar', 'Monferno', 'Infernape', 'Piplup', 'Prinplup', 'Empoleon', 'Starly', 'Staravia', 'Staraptor', 'Bidoof', 'Bibarel', 'Kricketot', 'Kricketune', 'Shinx', 'Luxio', 'Luxray', 'Budew', 'Roserade', 'Cranidos', 'Rampardos', 'Shieldon', 'Bastiodon', 'Burmy', 'Wormadam', 'Mothim', 'Combee', 'Vespiquen', 'Pachirisu', 'Buizel', 'Floatzel', 'Cherubi', 'Cherrim', 'Shellos', 'Gastrodon', 'Ambipom', 'Drifloon', 'Drifblim', 'Buneary', 'Lopunny', 'Mismagius', 'Honchkrow', 'Glameow', 'Purugly', 'Chingling', 'Stunky', 'Skuntank', 'Bronzor', 'Bronzong', 'Bonsly', 'Mime Jr.', 'Happiny', 'Chatot', 'Spiritomb', 'Gible', 'Gabite', 'Garchomp', 'Munchlax', 'Riolu', 'Lucario', 'Hippopotas', 'Hippowdon', 'Skorupi', 'Drapion', 'Croagunk', 'Toxicroak', 'Carnivine', 'Finneon', 'Lumineon', 'Mantyke', 'Snover', 'Abomasnow', 'Weavile', 'Magnezone', 'Lickilicky', 'Rhyperior', 'Tangrowth', 'Electivire', 'Magmortar', 'Togekiss', 'Yanmega', 'Leafeon', 'Glaceon', 'Gliscor', 'Mamoswine', 'Porygon-Z', 'Gallade', 'Probopass', 'Dusknoir', 'Froslass', 'Rotom', 'Uxie', 'Mesprit', 'Azelf', 'Dialga', 'Palkia', 'Heatran', 'Regigigas', 'Giratina', 'Cresselia', 'Phione', 'Manaphy', 'Darkrai', 'Shaymin', 'Arceus', 'Victini', 'Snivy', 'Servine', 'Serperior', 'Tepig', 'Pignite', 'Emboar', 'Oshawott', 'Dewott', 'Samurott', 'Patrat', 'Watchog', 'Lillipup', 'Herdier', 'Stoutland', 'Purrloin', 'Liepard', 'Pansage', 'Simisage', 'Pansear', 'Simisear', 'Panpour', 'Simipour', 'Munna', 'Musharna', 'Pidove', 'Tranquill', 'Unfezant', 'Blitzle', 'Zebstrika', 'Roggenrola', 'Boldore', 'Gigalith', 'Woobat', 'Swoobat', 'Drilbur', 'Excadrill', 'Audino', 'Timburr', 'Gurdurr', 'Conkeldurr', 'Tympole', 'Palpitoad', 'Seismitoad', 'Throh', 'Sawk', 'Sewaddle', 'Swadloon', 'Leavanny', 'Venipede', 'Whirlipede', 'Scolipede', 'Cottonee', 'Whimsicott', 'Petilil', 'Lilligant', 'Basculin', 'Sandile', 'Krokorok', 'Krookodile', 'Darumaka', 'Darmanitan', 'Maractus', 'Dwebble', 'Crustle', 'Scraggy', 'Scrafty', 'Sigilyph', 'Yamask', 'Cofagrigus', 'Tirtouga', 'Carracosta', 'Archen', 'Archeops', 'Trubbish', 'Garbodor', 'Zorua', 'Zoroark', 'Minccino', 'Cinccino', 'Gothita', 'Gothorita', 'Gothitelle', 'Solosis', 'Duosion', 'Reuniclus', 'Ducklett', 'Swanna', 'Vanillite', 'Vanillish', 'Vanilluxe', 'Deerling', 'Sawsbuck', 'Emolga', 'Karrablast', 'Escavalier', 'Foongus', 'Amoonguss', 'Frillish', 'Jellicent', 'Alomomola', 'Joltik', 'Galvantula', 'Ferroseed', 'Ferrothorn', 'Klink', 'Klang', 'Klinklang', 'Tynamo', 'Eelektrik', 'Eelektross', 'Elgyem', 'Beheeyem', 'Litwick', 'Lampent', 'Chandelure', 'Axew', 'Fraxure', 'Haxorus', 'Cubchoo', 'Beartic', 'Cryogonal', 'Shelmet', 'Accelgor', 'Stunfisk', 'Mienfoo', 'Mienshao', 'Druddigon', 'Golett', 'Golurk', 'Pawniard', 'Bisharp', 'Bouffalant', 'Rufflet', 'Braviary', 'Vullaby', 'Mandibuzz', 'Heatmor', 'Durant', 'Deino', 'Zweilous', 'Hydreigon', 'Larvesta', 'Volcarona', 'Cobalion', 'Terrakion', 'Virizion', 'Tornadus', 'Thundurus', 'Reshiram', 'Zekrom', 'Landorus', 'Kyurem', 'Keldeo', 'Meloetta', 'Genesect', 'Chespin', 'Quilladin', 'Chesnaught', 'Fennekin', 'Braixen', 'Delphox', 'Froakie', 'Frogadier', 'Greninja', 'Bunnelby', 'Diggersby', 'Fletchling', 'Fletchinder', 'Talonflame', 'Scatterbug', 'Spewpa', 'Vivillon', 'Litleo', 'Pyroar', 'Flabébé', 'Floette', 'Florges', 'Skiddo', 'Gogoat', 'Pancham', 'Pangoro', 'Furfrou', 'Espurr', 'Meowstic', 'Honedge', 'Doublade', 'Aegislash', 'Spritzee', 'Aromatisse', 'Swirlix', 'Slurpuff', 'Inkay', 'Malamar', 'Binacle', 'Barbaracle', 'Skrelp', 'Dragalge', 'Clauncher', 'Clawitzer', 'Helioptile', 'Heliolisk', 'Tyrunt', 'Tyrantrum', 'Amaura', 'Aurorus', 'Sylveon', 'Hawlucha', 'Dedenne', 'Carbink', 'Goomy', 'Sliggoo', 'Goodra', 'Klefki', 'Phantump', 'Trevenant', 'Pumpkaboo', 'Gourgeist', 'Bergmite', 'Avalugg', 'Noibat', 'Noivern', 'Xerneas', 'Yveltal', 'Zygarde', 'Diancie', 'Hoopa', 'Volcanion'] )
    species_base = species_base_dict[enemy_pokemon]
    if (enemy_pokemon == 'Zigzagoon' or 'Poochyena' or 'Wurmple') and (game == 'Omega Ruby and Alpha Sapphire'):
        species_base = 56
    
    faint_level = st.text_input(f"What is the Average Level of the {enemy_pokemon}s you will be Battling?")
    
    if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
    else:
        faint_level = int(faint_level)
    
    if st.segmented_control('Need Help for finding Average Level?', 'Help'):
        st.markdown('You can find this number here: https://bulbapedia.bulbagarden.net/wiki/Kalos_Route_1 or https://bulbapedia.bulbagarden.net/wiki/Hoenn_Route_101.')
        st.markdown(':yellow[Go to the route (Scroll to the very bottom of page), find the encounter and it\'s average level.]')
    
    if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Is the Exp. Share OFF? (Leave switch off if Exp Share is ON)"):
            xp_share_on = False
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
            if st.toggle(f"Is {pokemon_train} from a Different Language Game?"):
                diff_lang = True
        if st.toggle(f"Is {pokemon_train} past the level it would originally evolved?"):
            past_evo_level = True
        if st.toggle(f"Does {pokemon_train} have high affection with you? (At least 2 hearts in Poke-amie)"):
            high_friendship = True
        exp_opower_name = st.selectbox("Which O-Power is in effect?", ['None', "Exp. Point Power Level 1", "Exp. Point Power Level 2", "Exp. Point Power Level 3/S/MAX"])
        if st.toggle(f"Do you care about any Experience that {pokemon_train} may already have in it\'s current level?"):
            you_care = True
            xp_to_next = st.text_input(f"How much Experience does {pokemon_train} have left in its current level (You can check in {pokemon_train}\'s summary screen.')")
            
            if str(xp_to_next).isdigit() == False or int(xp_to_next) < 0:
                st.markdown(
                    """
                    :red[Enter a Valid Value of Experience or a default of 1 Experience Points left will be applied.]
                    """
                )
                xp_to_next = 1
            else:
                xp_to_next = int(xp_to_next)
    if exp_opower_name == "Exp. Point Power Level 3/S/MAX":
        exp_opower = 5
    elif exp_opower_name == "Exp. Point Power Level 2":
        exp_opower = 2
    elif exp_opower_name == "Exp. Point Power Level 1":
        exp_opower = 1
    elif exp_opower_name == "Exp. Point Power Level 1":
        exp_opower = 0
    
    if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
        def how_many_battles(current_level:int, wanted_level:int, xp_type:str, xp_to_next:int, you_care:bool, species_base:int, faint_level:int, trainer_faint:bool, was_in_battle:bool, xp_share_on:bool, ot:bool, diff_lang: bool, lucky_egg:bool, past_evo_level:bool, high_friendship:bool, exp_opower:int):
           
           num_of_battles = 0
           xp_need = int(xp_needed(current_level, wanted_level, xp_type, xp_to_next, you_care))
           print(xp_need)
           xp_per_battle = int(gen_six_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, diff_lang, lucky_egg, past_evo_level, high_friendship, exp_opower))
           print(xp_per_battle)
           while xp_need > 0:
              num_of_battles += 1
              xp_need = xp_need - xp_per_battle
              print(xp_need)
              
           return num_of_battles
        
        num_of_battle = how_many_battles(current_level, wanted_level, xp_type, xp_to_next, you_care, species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, diff_lang, lucky_egg, past_evo_level, high_friendship, exp_opower)
        st.markdown(f'You would need :green[{num_of_battle}] battles to train {pokemon_train}.')
    

elif which_calc == 'Gen 6 Battle Experience':
   
   current_level = 2
   xp_to_next = 1
   you_care = False
   trainer_faint = False
   xp_share_on = True
   ot = True
   diff_lang = False
   lucky_egg = False
   past_evo_level = False
   high_friendship = False
   exp_opower_name = 'None'
   exp_opower = 0
   was_in_battle = True
   species_base_dict = {'Bulbasaur': 64, 'Ivysaur': 142, 'Venusaur': 236, 'Mega Venusaur': 281, 'Charmander': 62, 'Charmeleon': 142, 'Charizard': 240, 'Mega Charizard X': 285, 'Mega Charizard Y': 285, 'Squirtle': 63, 'Wartortle': 142, 'Blastoise': 239, 'Mega Blastoise': 284, 'Caterpie': 39, 'Metapod': 72, 'Butterfree': 178, 'Weedle': 39, 'Kakuna': 72, 'Beedrill': 178, 'Mega Beedrill': 223, 'Pidgey': 50, 'Pidgeotto': 122, 'Mega Pidgeot': 261, 'Rattata': 51, 'Raticate': 145, 'Spearow': 52, 'Fearow': 155, 'Ekans': 58, 'Arbok': 153, 'Pikachu': 112, 'Raichu': 218, 'Sandshrew': 60, 'Sandslash': 158, 'Nidoran♀': 55, 'Nidorina': 128, 'Nidoqueen': 227, 'Nidoran♂': 55, 'Nidorino': 128, 'Nidoking': 227, 'Clefairy': 113, 'Clefable': 217, 'Vulpix': 60, 'Ninetales': 177, 'Jigglypuff': 95, 'Wigglytuff': 196, 'Zubat': 49, 'Golbat': 159, 'Oddish': 64, 'Gloom': 138, 'Vileplume': 221, 'Paras': 57, 'Parasect': 142, 'Venonat': 61, 'Venomoth': 158, 'Diglett': 53, 'Dugtrio': 142, 'Meowth': 58, 'Persian': 154, 'Psyduck': 64, 'Golduck': 175, 'Mankey': 61, 'Primeape': 159, 'Growlithe': 70, 'Arcanine': 194, 'Poliwag': 60, 'Poliwhirl': 135, 'Poliwrath': 230, 'Abra': 62, 'Kadabra': 140, 'Alakazam': 225, 'Mega Alakazam': 266, 'Machop': 61, 'Machoke': 142, 'Machamp': 227, 'Bellsprout': 60, 'Weepinbell': 137, 'Victreebel': 221, 'Tentacool': 67, 'Tentacruel': 180, 'Geodude': 60, 'Graveler': 137, 'Golem': 223, 'Ponyta': 82, 'Rapidash': 175, 'Slowpoke': 63, 'Slowbro': 172, 'Mega Slowbro': 207, 'Magnemite': 65, 'Magneton': 163, "Farfetch'd": 123, 'Doduo': 62, 'Dodrio': 161, 'Seel': 65, 'Dewgong': 166, 'Grimer': 65, 'Muk': 175, 'Shellder': 61, 'Cloyster': 184, 'Gastly': 62, 'Haunter': 142, 'Gengar': 225, 'Mega Gengar': 270, 'Onix': 77, 'Drowzee': 66, 'Hypno': 169, 'Krabby': 65, 'Kingler': 166, 'Voltorb': 66, 'Electrode': 168, 'Exeggcute': 65, 'Exeggutor': 182, 'Cubone': 64, 'Marowak': 149, 'Hitmonlee': 159, 'Hitmonchan': 159, 'Lickitung': 77, 'Koffing': 68, 'Weezing': 172, 'Rhyhorn': 69, 'Rhydon': 170, 'Chansey': 395, 'Tangela': 87, 'Kangaskhan': 172, 'Mega Kangaskhan': 207, 'Horsea': 59, 'Seadra': 154, 'Goldeen': 64, 'Seaking': 158, 'Staryu': 68, 'Starmie': 182, 'Mr. Mime': 161, 'Scyther': 100, 'Jynx': 159, 'Electabuzz': 172, 'Magmar': 173, 'Pinsir': 175, 'Mega Pinsir': 210, 'Tauros': 172, 'Magikarp': 40, 'Gyarados': 189, 'Mega Gyarados': 224, 'Lapras': 187, 'Ditto': 101, 'Eevee': 65, 'Vaporeon': 184, 'Jolteon': 184, 'Flareon': 184, 'Porygon': 79, 'Omanyte': 71, 'Omastar': 173, 'Kabuto': 71, 'Kabutops': 173, 'Aerodactyl': 180, 'Mega Aerodactyl': 215, 'Snorlax': 189, 'Articuno': 261, 'Zapdos': 261, 'Moltres': 261, 'Dratini': 60, 'Dragonair': 147, 'Dragonite': 270, 'Mewtwo': 306, 'Mega Mewtwo X': 351, 'Mega Mewtwo Y': 351, 'Mew': 270, 'Chikorita': 64, 'Bayleef': 142, 'Meganium': 236, 'Cyndaquil': 62, 'Quilava': 142, 'Typhlosion': 240, 'Totodile': 63, 'Croconaw': 142, 'Feraligatr': 239, 'Sentret': 43, 'Furret': 145, 'Hoothoot': 52, 'Noctowl': 155, 'Ledyba': 53, 'Ledian': 137, 'Spinarak': 50, 'Ariados': 137, 'Crobat': 241, 'Chinchou': 66, 'Lanturn': 161, 'Pichu': 41, 'Cleffa': 44, 'Igglybuff': 42, 'Togepi': 49, 'Togetic': 142, 'Natu': 64, 'Xatu': 165, 'Mareep': 56, 'Flaaffy': 128, 'Ampharos': 230, 'Mega Ampharos': 275, 'Bellossom': 221, 'Marill': 88, 'Azumarill': 189, 'Sudowoodo': 144, 'Politoed': 225, 'Hoppip': 50, 'Skiploom': 119, 'Jumpluff': 207, 'Aipom': 72, 'Sunkern': 36, 'Sunflora': 149, 'Yanma': 78, 'Wooper': 42, 'Quagsire': 151, 'Espeon': 184, 'Umbreon': 184, 'Murkrow': 81, 'Slowking': 172, 'Misdreavus': 87, 'Unown': 118, 'Wobbuffet': 142, 'Girafarig': 159, 'Pineco': 58, 'Forretress': 163, 'Dunsparce': 145, 'Gligar': 86, 'Steelix': 179, 'Mega Steelix': 214, 'Snubbull': 60, 'Granbull': 158, 'Qwilfish': 86, 'Scizor': 175, 'Mega Scizor': 210, 'Shuckle': 177, 'Heracross': 175, 'Mega Heracross': 210, 'Sneasel': 86, 'Teddiursa': 66, 'Ursaring': 175, 'Slugma': 50, 'Magcargo': 144, 'Swinub': 50, 'Piloswine': 158, 'Corsola': 133, 'Remoraid': 60, 'Octillery': 168, 'Delibird': 116, 'Mantine': 163, 'Skarmory': 163, 'Houndour': 66, 'Houndoom': 175, 'Mega Houndoom': 210, 'Kingdra': 243, 'Phanpy': 66, 'Donphan': 175, 'Porygon2': 180, 'Stantler': 163, 'Smeargle': 88, 'Tyrogue': 42, 'Hitmontop': 159, 'Smoochum': 61, 'Elekid': 72, 'Magby': 73, 'Miltank': 172, 'Blissey': 608, 'Raikou': 261, 'Entei': 261, 'Suicune': 261, 'Larvitar': 60, 'Pupitar': 144, 'Tyranitar': 270, 'Mega Tyranitar': 315, 'Lugia': 306, 'Ho-Oh': 306, 'Celebi': 270, 'Treecko': 62, 'Grovyle': 142, 'Sceptile': 239, 'Mega Sceptile': 284, 'Torchic': 62, 'Combusken': 142, 'Blaziken': 239, 'Mega Blaziken': 284, 'Mudkip': 62, 'Marshtomp': 142, 'Swampert': 241, 'Mega Swampert': 286, 'Poochyena': 44, 'Mightyena': 147, 'Zigzagoon': 48, 'Linoone': 147, 'Wurmple': 39, 'Silcoon': 72, 'Beautifly': 178, 'Cascoon': 41, 'Dustox': 135, 'Lotad': 44, 'Lombre': 119, 'Ludicolo': 216, 'Seedot': 44, 'Nuzleaf': 119, 'Shiftry': 216, 'Taillow': 54, 'Swellow': 151, 'Wingull': 54, 'Pelipper': 151, 'Ralts': 40, 'Kirlia': 97, 'Gardevoir': 233, 'Mega Gardevoir': 278, 'Surskit': 54, 'Masquerain': 145, 'Shroomish': 59, 'Breloom': 161, 'Slakoth': 56, 'Vigoroth': 154, 'Slaking': 252, 'Nincada': 53, 'Ninjask': 160, 'Shedinja': 83, 'Whismur': 48, 'Loudred': 126, 'Exploud': 221, 'Makuhita': 47, 'Hariyama': 166, 'Azurill': 38, 'Nosepass': 75, 'Skitty': 52, 'Delcatty': 133, 'Sableye': 133, 'Mega Sableye': 168, 'Mawile': 133, 'Mega Mawile': 168, 'Aron': 66, 'Lairon': 151, 'Aggron': 239, 'Mega Aggron': 284, 'Meditite': 56, 'Medicham': 144, 'Mega Medicham': 179, 'Electrike': 59, 'Manectric': 166, 'Mega Manectric': 201, 'Plusle': 142, 'Minun': 142, 'Volbeat': 140, 'Illumise': 140, 'Roselia': 140, 'Gulpin': 60, 'Swalot': 163, 'Carvanha': 61, 'Sharpedo': 161, 'Mega Sharpedo': 196, 'Wailmer': 80, 'Wailord': 175, 'Numel': 61, 'Camerupt': 161, 'Mega Camerupt': 196, 'Torkoal': 165, 'Spoink': 66, 'Grumpig': 165, 'Spinda': 126, 'Trapinch': 58, 'Vibrava': 119, 'Flygon': 234, 'Cacnea': 67, 'Cacturne': 166, 'Swablu': 62, 'Altaria': 172, 'Mega Altaria': 207, 'Zangoose': 160, 'Seviper': 160, 'Lunatone': 154, 'Solrock': 154, 'Barboach': 58, 'Whiscash': 164, 'Corphish': 62, 'Crawdaunt': 164, 'Baltoy': 60, 'Claydol': 175, 'Lileep': 71, 'Cradily': 173, 'Anorith': 71, 'Armaldo': 173, 'Feebas': 40, 'Milotic': 189, 'Castform': 147, 'Kecleon': 154, 'Shuppet': 59, 'Banette': 159, 'Mega Banette': 194, 'Duskull': 59, 'Dusclops': 159, 'Tropius': 161, 'Chimecho': 149, 'Absol': 163, 'Mega Absol': 198, 'Wynaut': 52, 'Snorunt': 60, 'Glalie': 168, 'Mega Glalie': 203, 'Spheal': 58, 'Sealeo': 144, 'Walrein': 239, 'Clamperl': 69, 'Huntail': 170, 'Gorebyss': 170, 'Relicanth': 170, 'Luvdisc': 116, 'Bagon': 60, 'Shelgon': 147, 'Salamence': 270, 'Mega Salamence': 315, 'Beldum': 60, 'Metang': 147, 'Metagross': 270, 'Mega Metagross': 315, 'Regirock': 261, 'Regice': 261, 'Registeel': 261, 'Latias': 270, 'Mega Latias': 315, 'Latios': 270, 'Mega Latios': 315, 'Kyogre': 302, 'Kyogre Primal Reversion': 347, 'Groudon': 302, 'Groudon Primal Reversion': 347, 'Rayquaza': 306, 'Mega Rayquaza': 351, 'Jirachi': 270, 'Deoxys': 270, 'Turtwig': 64, 'Grotle': 142, 'Torterra': 236, 'Chimchar': 62, 'Monferno': 142, 'Infernape': 240, 'Piplup': 63, 'Prinplup': 142, 'Empoleon': 239, 'Starly': 49, 'Staravia': 119, 'Staraptor': 218, 'Bidoof': 50, 'Bibarel': 144, 'Kricketot': 39, 'Kricketune': 134, 'Shinx': 53, 'Luxio': 127, 'Luxray': 235, 'Budew': 56, 'Roserade': 232, 'Cranidos': 70, 'Rampardos': 173, 'Shieldon': 70, 'Bastiodon': 173, 'Burmy': 45, 'Wormadam': 148, 'Mothim': 148, 'Combee': 49, 'Vespiquen': 166, 'Pachirisu': 142, 'Buizel': 66, 'Floatzel': 173, 'Cherubi': 55, 'Cherrim': 158, 'Shellos': 65, 'Gastrodon': 166, 'Ambipom': 169, 'Drifloon': 70, 'Drifblim': 174, 'Buneary': 70, 'Lopunny': 168, 'Mega Lopunny': 203, 'Mismagius': 173, 'Honchkrow': 177, 'Glameow': 62, 'Purugly': 158, 'Chingling': 57, 'Stunky': 66, 'Skuntank': 168, 'Bronzor': 60, 'Bronzong': 175, 'Bonsly': 58, 'Mime Jr.': 62, 'Happiny': 110, 'Chatot': 144, 'Spiritomb': 170, 'Gible': 60, 'Gabite': 144, 'Garchomp': 270, 'Mega Garchomp': 315, 'Munchlax': 78, 'Riolu': 57, 'Lucario': 184, 'Mega Lucario': 219, 'Hippopotas': 66, 'Hippowdon': 184, 'Skorupi': 66, 'Drapion': 175, 'Croagunk': 60, 'Toxicroak': 172, 'Carnivine': 159, 'Finneon': 66, 'Lumineon': 161, 'Mantyke': 69, 'Snover': 67, 'Abomasnow': 173, 'Mega Abomasnow': 208, 'Weavile': 179, 'Magnezone': 241, 'Lickilicky': 180, 'Rhyperior': 241, 'Tangrowth': 187, 'Electivire': 243, 'Magmortar': 243, 'Togekiss': 245, 'Yanmega': 180, 'Leafeon': 184, 'Glaceon': 184, 'Gliscor': 179, 'Mamoswine': 239, 'Porygon-Z': 241, 'Gallade': 233, 'Mega Gallade': 278, 'Probopass': 184, 'Dusknoir': 236, 'Froslass': 168, 'Rotom': 154, 'Alt Rotom': 182, 'Uxie': 261, 'Mesprit': 261, 'Azelf': 261, 'Dialga': 306, 'Palkia': 306, 'Heatran': 270, 'Regigigas': 302, 'Giratina': 306, 'Cresselia': 270, 'Phione': 216, 'Manaphy': 270, 'Darkrai': 270, 'Shaymin': 270, 'Arceus': 324, 'Victini': 270, 'Snivy': 62, 'Servine': 145, 'Serperior': 238, 'Tepig': 62, 'Pignite': 146, 'Emboar': 238, 'Oshawott': 62, 'Dewott': 145, 'Samurott': 238, 'Patrat': 51, 'Watchog': 147, 'Lillipup': 55, 'Herdier': 130, 'Stoutland': 225, 'Purrloin': 56, 'Liepard': 156, 'Pansage': 63, 'Simisage': 174, 'Pansear': 63, 'Simisear': 174, 'Panpour': 63, 'Simipour': 174, 'Munna': 58, 'Musharna': 170, 'Pidove': 53, 'Tranquill': 125, 'Unfezant': 220, 'Blitzle': 59, 'Zebstrika': 174, 'Roggenrola': 56, 'Boldore': 137, 'Gigalith': 232, 'Woobat': 63, 'Swoobat': 149, 'Drilbur': 66, 'Excadrill': 178, 'Audino': 390, 'Mega Audino': 425, 'Gurdurr': 142, 'Conkeldurr': 227, 'Tympole': 59, 'Palpitoad': 134, 'Seismitoad': 229, 'Throh': 163, 'Sawk': 163, 'Sewaddle': 62, 'Swadloon': 133, 'Leavanny': 225, 'Venipede': 52, 'Whirlipede': 126, 'Scolipede': 218, 'Cottonee': 56, 'Whimsicott': 168, 'Petilil': 56, 'Lilligant': 168, 'Basculin': 161, 'Sandile': 58, 'Krokorok': 123, 'Krookodile': 234, 'Darumaka': 63, 'Darmanitan Standard Mode': 168, 'Darmanitan Zen Mode': 189, 'Maractus': 161, 'Dwebble': 65, 'Crustle': 166, 'Scraggy': 70, 'Scrafty': 171, 'Sigilyph': 172, 'Yamask': 61, 'Cofagrigus': 169, 'Tirtouga': 71, 'Carracosta': 173, 'Archen': 71, 'Archeops': 177, 'Trubbish': 66, 'Garbodor': 166, 'Zorua': 66, 'Zoroark': 179, 'Minccino': 60, 'Cinccino': 165, 'Gothita': 58, 'Gothorita': 137, 'Gothitelle': 221, 'Solosis': 58, 'Duosion': 130, 'Reuniclus': 221, 'Ducklett': 61, 'Swanna': 166, 'Vanillite': 61, 'Vanillish': 138, 'Vanilluxe': 241, 'Deerling': 67, 'Sawsbuck': 166, 'Emolga': 150, 'Karrablast': 63, 'Escavalier': 173, 'Foongus': 59, 'Amoonguss': 162, 'Frillish': 67, 'Jellicent': 168, 'Alomomola': 165, 'Joltik': 64, 'Galvantula': 165, 'Ferroseed': 61, 'Ferrothorn': 171, 'Klink': 60, 'Klang': 154, 'Klinklang': 234, 'Tynamo': 55, 'Eelektrik': 142, 'Eelektross': 232, 'Elgyem': 67, 'Beheeyem': 170, 'Litwick': 55, 'Lampent': 130, 'Chandelure': 234, 'Axew': 64, 'Fraxure': 144, 'Haxorus': 243, 'Cubchoo': 61, 'Beartic': 170, 'Cryogonal': 170, 'Shelmet': 61, 'Accelgor': 173, 'Stunfisk': 165, 'Mienfoo': 70, 'Mienshao': 179, 'Druddigon': 170, 'Golett': 61, 'Golurk': 169, 'Pawniard': 68, 'Bisharp': 172, 'Bouffalant': 172, 'Rufflet': 70, 'Braviary': 179, 'Vullaby': 74, 'Mandibuzz': 179, 'Heatmor': 169, 'Durant': 169, 'Deino': 60, 'Zweilous': 147, 'Hydreigon': 270, 'Larvesta': 72, 'Volcarona': 248, 'Cobalion': 261, 'Terrakion': 261, 'Virizion': 261, 'Tornadus': 261, 'Thundurus': 261, 'Reshiram': 306, 'Zekrom': 306, 'Landorus': 270, 'Kyurem': 297, 'Kyurem Alt': 315, 'Keldeo': 261, 'Meloetta': 270, 'Genesect': 270, 'Chespin': 63, 'Quilladin': 142, 'Chesnaught': 239, 'Fennekin': 61, 'Braixen': 143, 'Delphox': 240, 'Froakie': 63, 'Frogadier': 142, 'Greninja': 239, 'Bunnelby': 47, 'Diggersby': 148, 'Fletchling': 56, 'Fletchinder': 134, 'Talonflame': 175, 'Scatterbug': 40, 'Spewpa': 75, 'Vivillon': 185, 'Litleo': 74, 'Pyroar': 177, 'Flab b ': 61, 'Floette': 130, 'Floette Eternal Flower': 243, 'Florges': 248, 'Skiddo': 70, 'Gogoat': 186, 'Pancham': 70, 'Pangoro': 173, 'Furfrou': 165, 'Espurr': 71, 'Meowstic': 163, 'Honedge': 65, 'Doublade': 157, 'Aegislash': 234, 'Spritzee': 68, 'Aromatisse': 162, 'Swirlix': 68, 'Slurpuff': 168, 'Inkay': 58, 'Malamar': 169, 'Binacle': 61, 'Barbaracle': 175, 'Skrelp': 64, 'Dragalge': 173, 'Clauncher': 66, 'Clawitzer': 100, 'Helioptile': 58, 'Heliolisk': 168, 'Tyrunt': 72, 'Tyrantrum': 182, 'Amaura': 72, 'Aurorus': 104, 'Sylveon': 184, 'Hawlucha': 175, 'Dedenne': 151, 'Carbink': 100, 'Goomy': 60, 'Sliggoo': 158, 'Goodra': 270, 'Klefki': 165, 'Phantump': 62, 'Trevenant': 166, 'Pumpkaboo': 67, 'Gourgeist': 173, 'Bergmite': 61, 'Avalugg': 180, 'Noibat': 49, 'Noivern': 187, 'Xerneas': 306, 'Yveltal': 306, 'Zygarde': 270, 'Diancie': 270, 'Mega Diancie': 315, 'Hoopa Confined': 270, 'Hoopa Unbound': 306, 'Volcanion': 270}
   
   st.title("Pokémon Gen 6 (XY and ORAS) Battle Experience Calculator")
   pokemon_train = st.selectbox('Which Pokémon Are You Training?', ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi', 'Treecko', 'Grovyle', 'Sceptile', 'Torchic', 'Combusken', 'Blaziken', 'Mudkip', 'Marshtomp', 'Swampert', 'Poochyena', 'Mightyena', 'Zigzagoon', 'Linoone', 'Wurmple', 'Silcoon', 'Beautifly', 'Cascoon', 'Dustox', 'Lotad', 'Lombre', 'Ludicolo', 'Seedot', 'Nuzleaf', 'Shiftry', 'Taillow', 'Swellow', 'Wingull', 'Pelipper', 'Ralts', 'Kirlia', 'Gardevoir', 'Surskit', 'Masquerain', 'Shroomish', 'Breloom', 'Slakoth', 'Vigoroth', 'Slaking', 'Nincada', 'Ninjask', 'Shedinja', 'Whismur', 'Loudred', 'Exploud', 'Makuhita', 'Hariyama', 'Azurill', 'Nosepass', 'Skitty', 'Delcatty', 'Sableye', 'Mawile', 'Aron', 'Lairon', 'Aggron', 'Meditite', 'Medicham', 'Electrike', 'Manectric', 'Plusle', 'Minun', 'Volbeat', 'Illumise', 'Roselia', 'Gulpin', 'Swalot', 'Carvanha', 'Sharpedo', 'Wailmer', 'Wailord', 'Numel', 'Camerupt', 'Torkoal', 'Spoink', 'Grumpig', 'Spinda', 'Trapinch', 'Vibrava', 'Flygon', 'Cacnea', 'Cacturne', 'Swablu', 'Altaria', 'Zangoose', 'Seviper', 'Lunatone', 'Solrock', 'Barboach', 'Whiscash', 'Corphish', 'Crawdaunt', 'Baltoy', 'Claydol', 'Lileep', 'Cradily', 'Anorith', 'Armaldo', 'Feebas', 'Milotic', 'Castform', 'Kecleon', 'Shuppet', 'Banette', 'Duskull', 'Dusclops', 'Tropius', 'Chimecho', 'Absol', 'Wynaut', 'Snorunt', 'Glalie', 'Spheal', 'Sealeo', 'Walrein', 'Clamperl', 'Huntail', 'Gorebyss', 'Relicanth', 'Luvdisc', 'Bagon', 'Shelgon', 'Salamence', 'Beldum', 'Metang', 'Metagross', 'Regirock', 'Regice', 'Registeel', 'Latias', 'Latios', 'Kyogre', 'Groudon', 'Rayquaza', 'Jirachi', 'Deoxys', 'Turtwig', 'Grotle', 'Torterra', 'Chimchar', 'Monferno', 'Infernape', 'Piplup', 'Prinplup', 'Empoleon', 'Starly', 'Staravia', 'Staraptor', 'Bidoof', 'Bibarel', 'Kricketot', 'Kricketune', 'Shinx', 'Luxio', 'Luxray', 'Budew', 'Roserade', 'Cranidos', 'Rampardos', 'Shieldon', 'Bastiodon', 'Burmy', 'Wormadam', 'Mothim', 'Combee', 'Vespiquen', 'Pachirisu', 'Buizel', 'Floatzel', 'Cherubi', 'Cherrim', 'Shellos', 'Gastrodon', 'Ambipom', 'Drifloon', 'Drifblim', 'Buneary', 'Lopunny', 'Mismagius', 'Honchkrow', 'Glameow', 'Purugly', 'Chingling', 'Stunky', 'Skuntank', 'Bronzor', 'Bronzong', 'Bonsly', 'Mime Jr.', 'Happiny', 'Chatot', 'Spiritomb', 'Gible', 'Gabite', 'Garchomp', 'Munchlax', 'Riolu', 'Lucario', 'Hippopotas', 'Hippowdon', 'Skorupi', 'Drapion', 'Croagunk', 'Toxicroak', 'Carnivine', 'Finneon', 'Lumineon', 'Mantyke', 'Snover', 'Abomasnow', 'Weavile', 'Magnezone', 'Lickilicky', 'Rhyperior', 'Tangrowth', 'Electivire', 'Magmortar', 'Togekiss', 'Yanmega', 'Leafeon', 'Glaceon', 'Gliscor', 'Mamoswine', 'Porygon-Z', 'Gallade', 'Probopass', 'Dusknoir', 'Froslass', 'Rotom', 'Uxie', 'Mesprit', 'Azelf', 'Dialga', 'Palkia', 'Heatran', 'Regigigas', 'Giratina', 'Cresselia', 'Phione', 'Manaphy', 'Darkrai', 'Shaymin', 'Arceus', 'Victini', 'Snivy', 'Servine', 'Serperior', 'Tepig', 'Pignite', 'Emboar', 'Oshawott', 'Dewott', 'Samurott', 'Patrat', 'Watchog', 'Lillipup', 'Herdier', 'Stoutland', 'Purrloin', 'Liepard', 'Pansage', 'Simisage', 'Pansear', 'Simisear', 'Panpour', 'Simipour', 'Munna', 'Musharna', 'Pidove', 'Tranquill', 'Unfezant', 'Blitzle', 'Zebstrika', 'Roggenrola', 'Boldore', 'Gigalith', 'Woobat', 'Swoobat', 'Drilbur', 'Excadrill', 'Audino', 'Timburr', 'Gurdurr', 'Conkeldurr', 'Tympole', 'Palpitoad', 'Seismitoad', 'Throh', 'Sawk', 'Sewaddle', 'Swadloon', 'Leavanny', 'Venipede', 'Whirlipede', 'Scolipede', 'Cottonee', 'Whimsicott', 'Petilil', 'Lilligant', 'Basculin', 'Sandile', 'Krokorok', 'Krookodile', 'Darumaka', 'Darmanitan', 'Maractus', 'Dwebble', 'Crustle', 'Scraggy', 'Scrafty', 'Sigilyph', 'Yamask', 'Cofagrigus', 'Tirtouga', 'Carracosta', 'Archen', 'Archeops', 'Trubbish', 'Garbodor', 'Zorua', 'Zoroark', 'Minccino', 'Cinccino', 'Gothita', 'Gothorita', 'Gothitelle', 'Solosis', 'Duosion', 'Reuniclus', 'Ducklett', 'Swanna', 'Vanillite', 'Vanillish', 'Vanilluxe', 'Deerling', 'Sawsbuck', 'Emolga', 'Karrablast', 'Escavalier', 'Foongus', 'Amoonguss', 'Frillish', 'Jellicent', 'Alomomola', 'Joltik', 'Galvantula', 'Ferroseed', 'Ferrothorn', 'Klink', 'Klang', 'Klinklang', 'Tynamo', 'Eelektrik', 'Eelektross', 'Elgyem', 'Beheeyem', 'Litwick', 'Lampent', 'Chandelure', 'Axew', 'Fraxure', 'Haxorus', 'Cubchoo', 'Beartic', 'Cryogonal', 'Shelmet', 'Accelgor', 'Stunfisk', 'Mienfoo', 'Mienshao', 'Druddigon', 'Golett', 'Golurk', 'Pawniard', 'Bisharp', 'Bouffalant', 'Rufflet', 'Braviary', 'Vullaby', 'Mandibuzz', 'Heatmor', 'Durant', 'Deino', 'Zweilous', 'Hydreigon', 'Larvesta', 'Volcarona', 'Cobalion', 'Terrakion', 'Virizion', 'Tornadus', 'Thundurus', 'Reshiram', 'Zekrom', 'Landorus', 'Kyurem', 'Keldeo', 'Meloetta', 'Genesect', 'Chespin', 'Quilladin', 'Chesnaught', 'Fennekin', 'Braixen', 'Delphox', 'Froakie', 'Frogadier', 'Greninja', 'Bunnelby', 'Diggersby', 'Fletchling', 'Fletchinder', 'Talonflame', 'Scatterbug', 'Spewpa', 'Vivillon', 'Litleo', 'Pyroar', 'Flabébé', 'Floette', 'Florges', 'Skiddo', 'Gogoat', 'Pancham', 'Pangoro', 'Furfrou', 'Espurr', 'Meowstic', 'Honedge', 'Doublade', 'Aegislash', 'Spritzee', 'Aromatisse', 'Swirlix', 'Slurpuff', 'Inkay', 'Malamar', 'Binacle', 'Barbaracle', 'Skrelp', 'Dragalge', 'Clauncher', 'Clawitzer', 'Helioptile', 'Heliolisk', 'Tyrunt', 'Tyrantrum', 'Amaura', 'Aurorus', 'Sylveon', 'Hawlucha', 'Dedenne', 'Carbink', 'Goomy', 'Sliggoo', 'Goodra', 'Klefki', 'Phantump', 'Trevenant', 'Pumpkaboo', 'Gourgeist', 'Bergmite', 'Avalugg', 'Noibat', 'Noivern', 'Xerneas', 'Yveltal', 'Zygarde', 'Diancie', 'Hoopa', 'Volcanion'] )
   enemy_pokemon = st.selectbox("Which Pokémon Are You Going to Be Battling?", ['Bulbasaur', 'Ivysaur', 'Venusaur', 'Charmander', 'Charmeleon', 'Charizard', 'Squirtle', 'Wartortle', 'Blastoise', 'Caterpie', 'Metapod', 'Butterfree', 'Weedle', 'Kakuna', 'Beedrill', 'Pidgey', 'Pidgeotto', 'Pidgeot', 'Rattata', 'Raticate', 'Spearow', 'Fearow', 'Ekans', 'Arbok', 'Pikachu', 'Raichu', 'Sandshrew', 'Sandslash', 'Nidoran♀', 'Nidorina', 'Nidoqueen', 'Nidoran♂', 'Nidorino', 'Nidoking', 'Clefairy', 'Clefable', 'Vulpix', 'Ninetales', 'Jigglypuff', 'Wigglytuff', 'Zubat', 'Golbat', 'Oddish', 'Gloom', 'Vileplume', 'Paras', 'Parasect', 'Venonat', 'Venomoth', 'Diglett', 'Dugtrio', 'Meowth', 'Persian', 'Psyduck', 'Golduck', 'Mankey', 'Primeape', 'Growlithe', 'Arcanine', 'Poliwag', 'Poliwhirl', 'Poliwrath', 'Abra', 'Kadabra', 'Alakazam', 'Machop', 'Machoke', 'Machamp', 'Bellsprout', 'Weepinbell', 'Victreebel', 'Tentacool', 'Tentacruel', 'Geodude', 'Graveler', 'Golem', 'Ponyta', 'Rapidash', 'Slowpoke', 'Slowbro', 'Magnemite', 'Magneton', "Farfetch'd", 'Doduo', 'Dodrio', 'Seel', 'Dewgong', 'Grimer', 'Muk', 'Shellder', 'Cloyster', 'Gastly', 'Haunter', 'Gengar', 'Onix', 'Drowzee', 'Hypno', 'Krabby', 'Kingler', 'Voltorb', 'Electrode', 'Exeggcute', 'Exeggutor', 'Cubone', 'Marowak', 'Hitmonlee', 'Hitmonchan', 'Lickitung', 'Koffing', 'Weezing', 'Rhyhorn', 'Rhydon', 'Chansey', 'Tangela', 'Kangaskhan', 'Horsea', 'Seadra', 'Goldeen', 'Seaking', 'Staryu', 'Starmie', 'Mr. Mime', 'Scyther', 'Jynx', 'Electabuzz', 'Magmar', 'Pinsir', 'Tauros', 'Magikarp', 'Gyarados', 'Lapras', 'Ditto', 'Eevee', 'Vaporeon', 'Jolteon', 'Flareon', 'Porygon', 'Omanyte', 'Omastar', 'Kabuto', 'Kabutops', 'Aerodactyl', 'Snorlax', 'Articuno', 'Zapdos', 'Moltres', 'Dratini', 'Dragonair', 'Dragonite', 'Mewtwo', 'Mew', 'Chikorita', 'Bayleef', 'Meganium', 'Cyndaquil', 'Quilava', 'Typhlosion', 'Totodile', 'Croconaw', 'Feraligatr', 'Sentret', 'Furret', 'Hoothoot', 'Noctowl', 'Ledyba', 'Ledian', 'Spinarak', 'Ariados', 'Crobat', 'Chinchou', 'Lanturn', 'Pichu', 'Cleffa', 'Igglybuff', 'Togepi', 'Togetic', 'Natu', 'Xatu', 'Mareep', 'Flaaffy', 'Ampharos', 'Bellossom', 'Marill', 'Azumarill', 'Sudowoodo', 'Politoed', 'Hoppip', 'Skiploom', 'Jumpluff', 'Aipom', 'Sunkern', 'Sunflora', 'Yanma', 'Wooper', 'Quagsire', 'Espeon', 'Umbreon', 'Murkrow', 'Slowking', 'Misdreavus', 'Unown', 'Wobbuffet', 'Girafarig', 'Pineco', 'Forretress', 'Dunsparce', 'Gligar', 'Steelix', 'Snubbull', 'Granbull', 'Qwilfish', 'Scizor', 'Shuckle', 'Heracross', 'Sneasel', 'Teddiursa', 'Ursaring', 'Slugma', 'Magcargo', 'Swinub', 'Piloswine', 'Corsola', 'Remoraid', 'Octillery', 'Delibird', 'Mantine', 'Skarmory', 'Houndour', 'Houndoom', 'Kingdra', 'Phanpy', 'Donphan', 'Porygon2', 'Stantler', 'Smeargle', 'Tyrogue', 'Hitmontop', 'Smoochum', 'Elekid', 'Magby', 'Miltank', 'Blissey', 'Raikou', 'Entei', 'Suicune', 'Larvitar', 'Pupitar', 'Tyranitar', 'Lugia', 'Ho-Oh', 'Celebi', 'Treecko', 'Grovyle', 'Sceptile', 'Torchic', 'Combusken', 'Blaziken', 'Mudkip', 'Marshtomp', 'Swampert', 'Poochyena', 'Mightyena', 'Zigzagoon', 'Linoone', 'Wurmple', 'Silcoon', 'Beautifly', 'Cascoon', 'Dustox', 'Lotad', 'Lombre', 'Ludicolo', 'Seedot', 'Nuzleaf', 'Shiftry', 'Taillow', 'Swellow', 'Wingull', 'Pelipper', 'Ralts', 'Kirlia', 'Gardevoir', 'Surskit', 'Masquerain', 'Shroomish', 'Breloom', 'Slakoth', 'Vigoroth', 'Slaking', 'Nincada', 'Ninjask', 'Shedinja', 'Whismur', 'Loudred', 'Exploud', 'Makuhita', 'Hariyama', 'Azurill', 'Nosepass', 'Skitty', 'Delcatty', 'Sableye', 'Mawile', 'Aron', 'Lairon', 'Aggron', 'Meditite', 'Medicham', 'Electrike', 'Manectric', 'Plusle', 'Minun', 'Volbeat', 'Illumise', 'Roselia', 'Gulpin', 'Swalot', 'Carvanha', 'Sharpedo', 'Wailmer', 'Wailord', 'Numel', 'Camerupt', 'Torkoal', 'Spoink', 'Grumpig', 'Spinda', 'Trapinch', 'Vibrava', 'Flygon', 'Cacnea', 'Cacturne', 'Swablu', 'Altaria', 'Zangoose', 'Seviper', 'Lunatone', 'Solrock', 'Barboach', 'Whiscash', 'Corphish', 'Crawdaunt', 'Baltoy', 'Claydol', 'Lileep', 'Cradily', 'Anorith', 'Armaldo', 'Feebas', 'Milotic', 'Castform', 'Kecleon', 'Shuppet', 'Banette', 'Duskull', 'Dusclops', 'Tropius', 'Chimecho', 'Absol', 'Wynaut', 'Snorunt', 'Glalie', 'Spheal', 'Sealeo', 'Walrein', 'Clamperl', 'Huntail', 'Gorebyss', 'Relicanth', 'Luvdisc', 'Bagon', 'Shelgon', 'Salamence', 'Beldum', 'Metang', 'Metagross', 'Regirock', 'Regice', 'Registeel', 'Latias', 'Latios', 'Kyogre', 'Groudon', 'Rayquaza', 'Jirachi', 'Deoxys', 'Turtwig', 'Grotle', 'Torterra', 'Chimchar', 'Monferno', 'Infernape', 'Piplup', 'Prinplup', 'Empoleon', 'Starly', 'Staravia', 'Staraptor', 'Bidoof', 'Bibarel', 'Kricketot', 'Kricketune', 'Shinx', 'Luxio', 'Luxray', 'Budew', 'Roserade', 'Cranidos', 'Rampardos', 'Shieldon', 'Bastiodon', 'Burmy', 'Wormadam', 'Mothim', 'Combee', 'Vespiquen', 'Pachirisu', 'Buizel', 'Floatzel', 'Cherubi', 'Cherrim', 'Shellos', 'Gastrodon', 'Ambipom', 'Drifloon', 'Drifblim', 'Buneary', 'Lopunny', 'Mismagius', 'Honchkrow', 'Glameow', 'Purugly', 'Chingling', 'Stunky', 'Skuntank', 'Bronzor', 'Bronzong', 'Bonsly', 'Mime Jr.', 'Happiny', 'Chatot', 'Spiritomb', 'Gible', 'Gabite', 'Garchomp', 'Munchlax', 'Riolu', 'Lucario', 'Hippopotas', 'Hippowdon', 'Skorupi', 'Drapion', 'Croagunk', 'Toxicroak', 'Carnivine', 'Finneon', 'Lumineon', 'Mantyke', 'Snover', 'Abomasnow', 'Weavile', 'Magnezone', 'Lickilicky', 'Rhyperior', 'Tangrowth', 'Electivire', 'Magmortar', 'Togekiss', 'Yanmega', 'Leafeon', 'Glaceon', 'Gliscor', 'Mamoswine', 'Porygon-Z', 'Gallade', 'Probopass', 'Dusknoir', 'Froslass', 'Rotom', 'Uxie', 'Mesprit', 'Azelf', 'Dialga', 'Palkia', 'Heatran', 'Regigigas', 'Giratina', 'Cresselia', 'Phione', 'Manaphy', 'Darkrai', 'Shaymin', 'Arceus', 'Victini', 'Snivy', 'Servine', 'Serperior', 'Tepig', 'Pignite', 'Emboar', 'Oshawott', 'Dewott', 'Samurott', 'Patrat', 'Watchog', 'Lillipup', 'Herdier', 'Stoutland', 'Purrloin', 'Liepard', 'Pansage', 'Simisage', 'Pansear', 'Simisear', 'Panpour', 'Simipour', 'Munna', 'Musharna', 'Pidove', 'Tranquill', 'Unfezant', 'Blitzle', 'Zebstrika', 'Roggenrola', 'Boldore', 'Gigalith', 'Woobat', 'Swoobat', 'Drilbur', 'Excadrill', 'Audino', 'Timburr', 'Gurdurr', 'Conkeldurr', 'Tympole', 'Palpitoad', 'Seismitoad', 'Throh', 'Sawk', 'Sewaddle', 'Swadloon', 'Leavanny', 'Venipede', 'Whirlipede', 'Scolipede', 'Cottonee', 'Whimsicott', 'Petilil', 'Lilligant', 'Basculin', 'Sandile', 'Krokorok', 'Krookodile', 'Darumaka', 'Darmanitan', 'Maractus', 'Dwebble', 'Crustle', 'Scraggy', 'Scrafty', 'Sigilyph', 'Yamask', 'Cofagrigus', 'Tirtouga', 'Carracosta', 'Archen', 'Archeops', 'Trubbish', 'Garbodor', 'Zorua', 'Zoroark', 'Minccino', 'Cinccino', 'Gothita', 'Gothorita', 'Gothitelle', 'Solosis', 'Duosion', 'Reuniclus', 'Ducklett', 'Swanna', 'Vanillite', 'Vanillish', 'Vanilluxe', 'Deerling', 'Sawsbuck', 'Emolga', 'Karrablast', 'Escavalier', 'Foongus', 'Amoonguss', 'Frillish', 'Jellicent', 'Alomomola', 'Joltik', 'Galvantula', 'Ferroseed', 'Ferrothorn', 'Klink', 'Klang', 'Klinklang', 'Tynamo', 'Eelektrik', 'Eelektross', 'Elgyem', 'Beheeyem', 'Litwick', 'Lampent', 'Chandelure', 'Axew', 'Fraxure', 'Haxorus', 'Cubchoo', 'Beartic', 'Cryogonal', 'Shelmet', 'Accelgor', 'Stunfisk', 'Mienfoo', 'Mienshao', 'Druddigon', 'Golett', 'Golurk', 'Pawniard', 'Bisharp', 'Bouffalant', 'Rufflet', 'Braviary', 'Vullaby', 'Mandibuzz', 'Heatmor', 'Durant', 'Deino', 'Zweilous', 'Hydreigon', 'Larvesta', 'Volcarona', 'Cobalion', 'Terrakion', 'Virizion', 'Tornadus', 'Thundurus', 'Reshiram', 'Zekrom', 'Landorus', 'Kyurem', 'Keldeo', 'Meloetta', 'Genesect', 'Chespin', 'Quilladin', 'Chesnaught', 'Fennekin', 'Braixen', 'Delphox', 'Froakie', 'Frogadier', 'Greninja', 'Bunnelby', 'Diggersby', 'Fletchling', 'Fletchinder', 'Talonflame', 'Scatterbug', 'Spewpa', 'Vivillon', 'Litleo', 'Pyroar', 'Flabébé', 'Floette', 'Florges', 'Skiddo', 'Gogoat', 'Pancham', 'Pangoro', 'Furfrou', 'Espurr', 'Meowstic', 'Honedge', 'Doublade', 'Aegislash', 'Spritzee', 'Aromatisse', 'Swirlix', 'Slurpuff', 'Inkay', 'Malamar', 'Binacle', 'Barbaracle', 'Skrelp', 'Dragalge', 'Clauncher', 'Clawitzer', 'Helioptile', 'Heliolisk', 'Tyrunt', 'Tyrantrum', 'Amaura', 'Aurorus', 'Sylveon', 'Hawlucha', 'Dedenne', 'Carbink', 'Goomy', 'Sliggoo', 'Goodra', 'Klefki', 'Phantump', 'Trevenant', 'Pumpkaboo', 'Gourgeist', 'Bergmite', 'Avalugg', 'Noibat', 'Noivern', 'Xerneas', 'Yveltal', 'Zygarde', 'Diancie', 'Hoopa', 'Volcanion'] )
   species_base = species_base_dict[enemy_pokemon]
   faint_level = st.text_input(f"What is the Level of the {enemy_pokemon} you will be Battling?")
    
   if str(faint_level).isdigit() == False or int(faint_level) < 0 or int(faint_level) > 100:
        st.markdown(
            """
            :red[Please Enter a Valid Level or Default of Level 50 will be applied]
            """
        )
        faint_level = 50
   else:
        faint_level = int(faint_level)
   if st.toggle("Advanced Controls (Lucky Egg, OT, High Affection, Exp Share, and etc)"):
        if st.toggle(f"Does your {pokemon_train} Have a Lucky Egg?"):
            lucky_egg = True
        if st.toggle("Is the Exp. Share OFF? (Leave switch off if Exp Share is ON)"):
            xp_share_on = False
        if st.toggle(f"Does {pokemon_train} only stay in the party during Training?"):
            was_in_battle = False
        
        if (was_in_battle == False and xp_share_on == False):
            st.markdown(
                """:red[Pokemon will get no exp from battle, use it in battle or turn on exp share.]"""
            )
        if st.toggle(f"Are these {enemy_pokemon} owned by a Trainer?"):
            trainer_faint = True
        if st.toggle(f"Are you NOT the Original Trainer of {pokemon_train}?"):
            ot = False
            if st.toggle(f"Is {pokemon_train} from a Different Language Game?"):
                diff_lang = True
        if st.toggle(f"Does {pokemon_train} have high affection with you? (At least 2 hearts in Poke-amie)"):
            high_friendship = True
        exp_opower_name = st.selectbox("Which O-Power is in effect?", ['None', "Exp. Point Power Level 1", "Exp. Point Power Level 2", "Exp. Point Power Level 3/S/MAX"])
        
   if exp_opower_name == "Exp. Point Power Level 3/S/MAX":
      exp_opower = 5
   elif exp_opower_name == "Exp. Point Power Level 2":
      exp_opower = 2
   elif exp_opower_name == "Exp. Point Power Level 1":
      exp_opower = 1
   elif exp_opower_name == "Exp. Point Power Level 1":
      exp_opower = 0
   if st.segmented_control('Press the Button Below for Your Results:', 'Results'):
           xp_per_battle = int(gen_six_xp(species_base, faint_level, trainer_faint, was_in_battle, xp_share_on, ot, diff_lang, lucky_egg, past_evo_level, high_friendship, exp_opower))
           st.markdown(f'You would get :green[{xp_per_battle}] Experience Points.')
st.markdown(':red[Please send bug reports or suggestions to: https://forms.gle/18PCYyMPtE8EbNoC7]')
st.markdown(':orange[This Calculator is not associatied, affiliated or otherwise with The Pokemon Company International, or any of it\'s shareholders]')

   
        
    
        
        
           
            
        
            
    

