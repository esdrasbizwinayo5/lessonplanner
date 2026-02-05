import random

import unicodedata

def normalize_subject(text):
    return unicodedata.normalize("NFKD", text) \
        .encode("ascii", "ignore") \
        .decode("ascii") \
        .strip() \
        .lower()


# ======================================================
# SUBJECT-SPECIFIC CONTENT BANKS (HIGHLY DETAILED)
# ======================================================

# NEW TEMPLATES

SUBJECT_TEMPLATES_NEW = {

    # ===================== MATHEMATICS =====================
    "mathematics": {
        "development_teacher": (
            "1. Demonstrate step-by-step solving of problems in {lesson_title} using clear worked examples.\n"
            "2. Model reasoning processes such as identifying patterns, choosing suitable operations, and checking answers.\n"
            "3. Facilitate group work where learners compare methods and explain alternative solutions.\n"
            "4. Introduce {lesson_title} using real-life situations familiar to learners.\n"
            "5. Guide learners to estimate answers before exact calculations.\n"
            "6. Ask probing questions that require justification of steps.\n"
            "7. Demonstrate correct use of mathematical tools.\n"
            "8. Organize pair work with graded problem difficulty.\n"
            "9. Integrate mathematical games or puzzles related to {lesson_title}.\n"
            "10. Provide guided practice with immediate feedback.\n"
            "11. Encourage learners to create word problems.\n"
            "12. Summarize key ideas and link to prior knowledge."
        ),
        "development_learner": (
            "1. Solve individual and group problems related to {lesson_title}.\n"
            "2. Explain reasoning during discussions.\n"
            "3. Compare solution methods with peers.\n"
            "4. Identify real-life applications of the topic.\n"
            "5. Estimate answers before solving fully.\n"
            "6. Justify solutions using mathematical language.\n"
            "7. Use mathematical tools correctly.\n"
            "8. Work collaboratively on graded problems.\n"
            "9. Participate in math games or puzzles.\n"
            "10. Correct mistakes using feedback.\n"
            "11. Create and solve word problems.\n"
            "12. Reflect on learning outcomes."
        ),
    },

    # ===================== PHYSICS =====================
    "physics": {
        "development_teacher": (
            "1. Demonstrate physical principles in {lesson_title} using experiments.\n"
            "2. Explain formulas and guide correct substitution of values.\n"
            "3. Guide learners in collecting and analyzing data.\n"
            "4. Use demonstrations or simulations to visualize concepts.\n"
            "5. Relate physics concepts to everyday technology.\n"
            "6. Guide identification of variables in experiments.\n"
            "7. Demonstrate correct use of measuring instruments.\n"
            "8. Organize group experiments with clear roles.\n"
            "9. Ask learners to predict outcomes before experiments.\n"
            "10. Discuss sources of experimental errors.\n"
            "11. Solve real-life numerical problems.\n"
            "12. Summarize and link theory to practice."
        ),
        "development_learner": (
            "1. Participate actively in experiments.\n"
            "2. Solve numerical problems related to {lesson_title}.\n"
            "3. Analyze and interpret collected data.\n"
            "4. Observe and describe physical phenomena.\n"
            "5. Identify physics applications in daily life.\n"
            "6. Identify variables in experiments.\n"
            "7. Use measuring instruments correctly.\n"
            "8. Work collaboratively during experiments.\n"
            "9. Make predictions before experimentation.\n"
            "10. Discuss errors and improvements.\n"
            "11. Solve applied physics problems.\n"
            "12. Draw conclusions from activities."
        ),
    },

    # ===================== CHEMISTRY =====================
    "chemistry": {
        "development_teacher": (
            "1. Demonstrate chemical concepts using safe laboratory procedures.\n"
            "2. Show balancing of equations and reaction analysis.\n"
            "3. Enforce laboratory safety rules.\n"
            "4. Use models or charts to explain reactions.\n"
            "5. Relate chemical reactions to everyday life.\n"
            "6. Guide learners in observing chemical changes.\n"
            "7. Demonstrate correct use of apparatus.\n"
            "8. Organize practical group activities.\n"
            "9. Ask learners to predict reaction outcomes.\n"
            "10. Discuss environmental and health impacts.\n"
            "11. Provide guided problem-solving tasks.\n"
            "12. Review key concepts and symbols."
        ),
        "development_learner": (
            "1. Carry out experiments and record observations.\n"
            "2. Balance simple chemical equations.\n"
            "3. Follow laboratory safety rules.\n"
            "4. Interpret models and charts.\n"
            "5. Identify chemistry applications in daily life.\n"
            "6. Describe observed chemical changes.\n"
            "7. Use laboratory apparatus correctly.\n"
            "8. Work cooperatively in practicals.\n"
            "9. Predict reaction outcomes.\n"
            "10. Discuss environmental and health effects.\n"
            "11. Solve chemistry-related problems.\n"
            "12. Summarize learned concepts."
        ),
    },

    # ===================== BIOLOGY =====================
    "biology": {
        "development_teacher": (
            "1. Use diagrams, models or videos to explain {lesson_title}.\n"
            "2. Guide learners through practical observations.\n"
            "3. Relate biological concepts to health and environment.\n"
            "4. Demonstrate biological processes step by step.\n"
            "5. Organize field or simulated observations.\n"
            "6. Ask inquiry-based questions.\n"
            "7. Demonstrate safe handling of specimens.\n"
            "8. Encourage use of scientific vocabulary.\n"
            "9. Facilitate group investigations.\n"
            "10. Link structure to function.\n"
            "11. Use real-life biological case studies.\n"
            "12. Consolidate learning through discussion."
        ),
        "development_learner": (
            "1. Draw and label diagrams clearly.\n"
            "2. Record observations accurately.\n"
            "3. Apply concepts to real-life situations.\n"
            "4. Describe biological processes.\n"
            "5. Participate in field or simulated studies.\n"
            "6. Respond to inquiry-based questions.\n"
            "7. Handle specimens carefully.\n"
            "8. Use correct biological terminology.\n"
            "9. Conduct group investigations.\n"
            "10. Explain structure–function relationships.\n"
            "11. Analyze simple case studies.\n"
            "12. Reflect on learning outcomes."
        ),
    },

    # ===================== GEOGRAPHY =====================
    "geography": {
        "development_teacher": (
            "1. Use maps, atlases, diagrams and charts to explain {lesson_title}.\n"
            "2. Demonstrate interpretation of scales and symbols.\n"
            "3. Relate geography to the local environment.\n"
            "4. Guide learners in reading climate data.\n"
            "5. Use real-world case studies.\n"
            "6. Demonstrate sketch drawing techniques.\n"
            "7. Organize group map work.\n"
            "8. Ask analytical questions.\n"
            "9. Integrate environmental issues.\n"
            "10. Guide presentation of findings.\n"
            "11. Encourage comparison of regions.\n"
            "12. Summarize geographical concepts."
        ),
        "development_learner": (
            "1. Interpret maps and diagrams.\n"
            "2. Use scales and symbols correctly.\n"
            "3. Relate concepts to their environment.\n"
            "4. Analyze climate data.\n"
            "5. Discuss geographical case studies.\n"
            "6. Draw sketches and maps.\n"
            "7. Work in groups on map tasks.\n"
            "8. Answer analytical questions.\n"
            "9. Discuss environmental challenges.\n"
            "10. Present findings clearly.\n"
            "11. Compare different regions.\n"
            "12. Reflect on geographical learning."
        ),
    },

    # ===================== HISTORY =====================
    "history": {
        "development_teacher": (
            "1. Present historical events using timelines and stories.\n"
            "2. Explain causes and consequences of events.\n"
            "3. Use historical sources and images.\n"
            "4. Relate past events to present-day issues.\n"
            "5. Guide chronological organization of events.\n"
            "6. Encourage inquiry-based discussions.\n"
            "7. Explain key historical terms.\n"
            "8. Organize group discussions.\n"
            "9. Use role-play where appropriate.\n"
            "10. Guide document analysis.\n"
            "11. Encourage critical thinking.\n"
            "12. Summarize key historical lessons."
        ),
        "development_learner": (
            "1. Explain historical events.\n"
            "2. Identify causes and effects.\n"
            "3. Interpret historical images or sources.\n"
            "4. Relate past events to present.\n"
            "5. Organize events chronologically.\n"
            "6. Participate in discussions.\n"
            "7. Use correct historical vocabulary.\n"
            "8. Work collaboratively.\n"
            "9. Participate in role-plays.\n"
            "10. Analyze documents.\n"
            "11. Express critical opinions.\n"
            "12. Reflect on lessons learned."
        ),
    },

    # ===================== ENTREPRENEURSHIP =====================
    "entrepreneurship": {
        "development_teacher": (
            "1. Explain entrepreneurial concepts using real-life examples.\n"
            "2. Guide learners through business simulations.\n"
            "3. Encourage creativity and innovation.\n"
            "4. Introduce simple budgeting tasks.\n"
            "5. Demonstrate decision-making processes.\n"
            "6. Use business case studies.\n"
            "7. Organize group projects.\n"
            "8. Encourage teamwork.\n"
            "9. Guide basic market analysis.\n"
            "10. Facilitate learner presentations.\n"
            "11. Provide feedback on business ideas.\n"
            "12. Summarize entrepreneurial skills."
        ),
        "development_learner": (
            "1. Participate in business simulations.\n"
            "2. Develop simple business ideas.\n"
            "3. Demonstrate creativity in solutions.\n"
            "4. Prepare simple budgets.\n"
            "5. Make basic business decisions.\n"
            "6. Analyze business case studies.\n"
            "7. Work on group projects.\n"
            "8. Collaborate with peers.\n"
            "9. Conduct basic market analysis.\n"
            "10. Present business ideas.\n"
            "11. Improve ideas using feedback.\n"
            "12. Reflect on entrepreneurial skills."
        ),
    },

    # ===================== ENGLISH =====================
    "english": {
        "development_teacher": (
            "1. Model reading activities related to {lesson_title}.\n"
            "2. Guide listening comprehension exercises.\n"
            "3. Demonstrate correct pronunciation and intonation.\n"
            "4. Introduce vocabulary in context.\n"
            "5. Guide sentence and paragraph construction.\n"
            "6. Organize pair and group discussions.\n"
            "7. Use role-plays and dialogues.\n"
            "8. Encourage creative writing or storytelling.\n"
            "9. Ask comprehension and inference questions.\n"
            "10. Provide corrective feedback.\n"
            "11. Integrate songs, poems or short texts.\n"
            "12. Summarize language structures learned."
        ),
        "development_learner": (
            "1. Read texts and answer comprehension questions.\n"
            "2. Listen attentively and respond appropriately.\n"
            "3. Practice pronunciation and intonation.\n"
            "4. Use new vocabulary correctly.\n"
            "5. Write sentences or paragraphs.\n"
            "6. Participate in discussions.\n"
            "7. Perform role-plays or dialogues.\n"
            "8. Create short stories or compositions.\n"
            "9. Answer inference questions.\n"
            "10. Improve work using feedback.\n"
            "11. Participate in songs, poems or recitations.\n"
            "12. Reflect on language skills gained."
        ),
    },

    # ===================== KINYARWANDA / IKINYARWANDA =====================
    "ikinyarwanda": {
        "development_teacher": (
            "1. Kwerekana no kuyobora ibikorwa byo gusoma bijyanye n’{lesson_title}.\n"
            "2. Kuyobora imyitozo yo kumva no gusobanukirwa.\n"
            "3. Kwigisha imivugire n’inyandiko nyayo.\n"
            "4. Kumenyekanisha amagambo mashya mu ntero.\n"
            "5. Kuyobora kwandika interuro na paragarafu.\n"
            "6. Gutegura ibiganiro by’amatsinda.\n"
            "7. Gutegura imikino y’uruhare.\n"
            "8. Gushishikariza inkuru mvuga.\n"
            "9. Kubaza ibibazo byo gusesengura.\n"
            "10. Gutanga inama zo kunoza imvugo.\n"
            "11. Gukoresha indirimbo n’imivugo.\n"
            "12. Gusoza isomo hashimangirwa ibyizwe."
        ),
        "development_learner": (
            "1. Gusoma no gusubiza ibibazo.\n"
            "2. Kumva no gusubiza neza.\n"
            "3. Kwimenyereza imivugire iboneye.\n"
            "4. Gukoresha amagambo mashya.\n"
            "5. Kwandika interuro na paragarafu.\n"
            "6. Kugira uruhare mu biganiro.\n"
            "7. Gukina imikino y’uruhare.\n"
            "8. Kwandika inkuru ngufi.\n"
            "9. Gusubiza ibibazo byo gusesengura.\n"
            "10. Kunonosora imyandikire ukoresheje inama.\n"
            "11. Kuririmba no kuvuga imivugo.\n"
            "12. Gutekereza ku byo bize."
        ),
    },

    "kinyarwanda": {
        "development_teacher": (
            "1. Kwerekana no kuyobora ibikorwa byo gusoma bijyanye n’{lesson_title}.\n"
            "2. Kuyobora imyitozo yo kumva no gusobanukirwa.\n"
            "3. Kwigisha imivugire n’inyandiko nyayo.\n"
            "4. Kumenyekanisha amagambo mashya mu ntero.\n"
            "5. Kuyobora kwandika interuro na paragarafu.\n"
            "6. Gutegura ibiganiro by’amatsinda.\n"
            "7. Gutegura imikino y’uruhare.\n"
            "8. Gushishikariza inkuru mvuga.\n"
            "9. Kubaza ibibazo byo gusesengura.\n"
            "10. Gutanga inama zo kunoza imvugo.\n"
            "11. Gukoresha indirimbo n’imivugo.\n"
            "12. Gusoza isomo hashimangirwa ibyizwe."
        ),
        "development_learner": (
            "1. Gusoma no gusubiza ibibazo.\n"
            "2. Kumva no gusubiza neza.\n"
            "3. Kwimenyereza imivugire iboneye.\n"
            "4. Gukoresha amagambo mashya.\n"
            "5. Kwandika interuro na paragarafu.\n"
            "6. Kugira uruhare mu biganiro.\n"
            "7. Gukina imikino y’uruhare.\n"
            "8. Kwandika inkuru ngufi.\n"
            "9. Gusubiza ibibazo byo gusesengura.\n"
            "10. Kunonosora imyandikire ukoresheje inama.\n"
            "11. Kuririmba no kuvuga imivugo.\n"
            "12. Gutekereza ku byo bize."
        ),
    },

    # ===================== FRANÇAIS =====================
    "francais": {
        "development_teacher": (
            "1. Modéliser des activités de lecture liées à {lesson_title}.\n"
            "2. Guider des exercices de compréhension orale.\n"
            "3. Corriger la prononciation et l’intonation.\n"
            "4. Introduire le vocabulaire en contexte.\n"
            "5. Guider la construction des phrases et paragraphes.\n"
            "6. Organiser des discussions en groupes.\n"
            "7. Utiliser des jeux de rôles.\n"
            "8. Encourager la production écrite créative.\n"
            "9. Poser des questions de compréhension.\n"
            "10. Donner une rétroaction corrective.\n"
            "11. Utiliser chansons, poèmes ou textes courts.\n"
            "12. Résumer les notions linguistiques clés."
        ),
        "development_learner": (
            "1. Lire des textes et répondre aux questions.\n"
            "2. Écouter attentivement et réagir.\n"
            "3. Pratiquer la prononciation.\n"
            "4. Utiliser le vocabulaire appris.\n"
            "5. Rédiger des phrases ou paragraphes.\n"
            "6. Participer aux discussions.\n"
            "7. Jouer des dialogues.\n"
            "8. Produire de courts textes.\n"
            "9. Répondre aux questions d’inférence.\n"
            "10. Améliorer les productions avec les conseils.\n"
            "11. Participer aux chants ou récitations.\n"
            "12. Réfléchir aux compétences acquises."
        ),
    },

    # ===================== KISWAHILI / SWAHILI =====================
    "kiswahili": {
        "development_teacher": (
            "1. Kuonyesha shughuli za kusoma zinazohusiana na {lesson_title}.\n"
            "2. Kuongoza mazoezi ya ufahamu wa kusikiliza.\n"
            "3. Kurekebisha matamshi na lafudhi.\n"
            "4. Kutambulisha msamiati katika muktadha.\n"
            "5. Kuongoza uundaji wa sentensi na aya.\n"
            "6. Kuandaa majadiliano ya vikundi.\n"
            "7. Kutumia michezo ya kuigiza.\n"
            "8. Kuhamasisha uandishi wa ubunifu.\n"
            "9. Kuuliza maswali ya ufahamu.\n"
            "10. Kutoa mrejesho wa kurekebisha.\n"
            "11. Kutumia nyimbo, mashairi au maandishi mafupi.\n"
            "12. Kufupisha miundo ya lugha iliyojifunzwa."
        ),
        "development_learner": (
            "1. Kusoma vifungu na kujibu maswali.\n"
            "2. Kusikiliza kwa makini na kujibu.\n"
            "3. Kufanya mazoezi ya matamshi.\n"
            "4. Kutumia msamiati mpya.\n"
            "5. Kuandika sentensi au aya.\n"
            "6. Kushiriki katika majadiliano.\n"
            "7. Kuigiza mazungumzo.\n"
            "8. Kuandika hadithi fupi.\n"
            "9. Kujibu maswali ya ufahamu wa kina.\n"
            "10. Kuboresha kazi kwa kutumia mrejesho.\n"
            "11. Kushiriki katika nyimbo au mashairi.\n"
            "12. Kutafakari ujuzi uliopatikana."
        ),
    },

    "swahili": {
        "development_teacher": (
            "1. Kuonyesha shughuli za kusoma zinazohusiana na {lesson_title}.\n"
            "2. Kuongoza mazoezi ya ufahamu wa kusikiliza.\n"
            "3. Kurekebisha matamshi na lafudhi.\n"
            "4. Kutambulisha msamiati katika muktadha.\n"
            "5. Kuongoza uundaji wa sentensi na aya.\n"
            "6. Kuandaa majadiliano ya vikundi.\n"
            "7. Kutumia michezo ya kuigiza.\n"
            "8. Kuhamasisha uandishi wa ubunifu.\n"
            "9. Kuuliza maswali ya ufahamu.\n"
            "10. Kutoa mrejesho wa kurekebisha.\n"
            "11. Kutumia nyimbo, mashairi au maandishi mafupi.\n"
            "12. Kufupisha miundo ya lugha iliyojifunzwa."
        ),
        "development_learner": (
            "1. Kusoma vifungu na kujibu maswali.\n"
            "2. Kusikiliza kwa makini na kujibu.\n"
            "3. Kufanya mazoezi ya matamshi.\n"
            "4. Kutumia msamiati mpya.\n"
            "5. Kuandika sentensi au aya.\n"
            "6. Kushiriki katika majadiliano.\n"
            "7. Kuigiza mazungumzo.\n"
            "8. Kuandika hadithi fupi.\n"
            "9. Kujibu maswali ya ufahamu wa kina.\n"
            "10. Kuboresha kazi kwa kutumia mrejesho.\n"
            "11. Kushiriki katika nyimbo au mashairi.\n"
            "12. Kutafakari ujuzi uliopatikana."
        ),
    },
}

# ======================================================
# DEFAULT TEMPLATE (for unsupported subjects)
# ======================================================
def default_template(section, subject, lesson_title):
    return {
        "development_teacher": (
            f"1. Explain key ideas and demonstrate examples from {subject}.\n"
            f"2. Guide learners in step-by-step activities related to {lesson_title}.\n"
            f"3. Support group or pair work to deepen understanding."
        ),
        "development_learner": (
            f"1. Participate in individual and group exercises on {lesson_title}.\n"
            f"2. Apply learned concepts to real or simulated tasks.\n"
            f"3. Present findings and collaborate with peers."
        ),
    }[section]


# ======================================================
# MAIN LESSON GENERATOR FUNCTION
# ======================================================

def extract_keywords(text):
    """
    Extract meaningful keywords from lesson title.
    """
    stopwords = {
        "and", "of", "the", "in", "on", "for", "to", "with", "by"
    }

    words = text.lower().split()
    return [w for w in words if w not in stopwords and len(w) > 3]

def pick_cbc_activities_related(
    teacher_text,
    learner_text,
    lesson_title,
    count=3
):
    teacher_list = [a.strip() for a in teacher_text.split("\n") if a.strip()]
    learner_list = [a.strip() for a in learner_text.split("\n") if a.strip()]

    keywords = extract_keywords(lesson_title)

    related_indices = []

    for i, activity in enumerate(teacher_list):
        activity_lower = activity.lower()
        if any(keyword in activity_lower for keyword in keywords):
            related_indices.append(i)

    # Fallback if not enough related activities
    if len(related_indices) < count:
        related_indices = list(range(len(teacher_list)))

    selected_indices = random.sample(
        related_indices,
        min(count, len(related_indices))
    )

    selected_teacher = [
        f"{i+1}. {teacher_list[idx].split('.', 1)[1].strip()}"
        for i, idx in enumerate(selected_indices)
    ]

    selected_learner = [
        f"{i+1}. {learner_list[idx].split('.', 1)[1].strip()}"
        for i, idx in enumerate(selected_indices)
    ]

    return "\n".join(selected_teacher), "\n".join(selected_learner)

# New function to generate development based on the lesson title

def generate_lesson_plan(subject, lesson_title, class_level):

    # ✅ normalize subject HERE
    subject_key = normalize_subject(subject)
    random.seed(f"{subject_key}-{lesson_title}-{class_level}")
    template = SUBJECT_TEMPLATES_NEW.get(subject_key)

    if template:
        teacher_full = template["development_teacher"].format(lesson_title=lesson_title)
        learner_full = template["development_learner"].format(lesson_title=lesson_title)
        dev_teacher, dev_learner = pick_cbc_activities_related(
            teacher_full, learner_full, lesson_title=lesson_title, count=3)

    else:
        dev_teacher = default_template("development_teacher", subject, lesson_title)
        dev_learner = default_template("development_learner", subject, lesson_title)


    # Materials (randomly selected)
    materials_list_en = [
        "Blackboard, chalk, duster",
        "Manila paper, markers, ruler",
        "Set squares, protractor, graph paper",
        "Laptop, projector, textbook",
        "Flashcards, charts, visual aids",
        "Notes, handouts and writing materials",
        "Models, specimens or manipulatives (depending on subject)",
    ]

    # Materials (randomly selected)
    materials_list_rw = [
    "Ikibaho cyandikwaho, igikoni, umwenda wo gusiba",
    "Impapuro za manila, amakaramu yo kwandikaho (markers), umurongo",
    "Ibikoresho byo gushushanya imirongo (set squares), protracteur, impapuro za gride",
    "Mudasobwa igendanwa, umushinga-nyerekana (projector), igitabo",
    "Amakarita y’amasomo (flashcards), amashusho, ibikoresho by’iyerekwa",
    "Inyandiko, impapuro z’amasomo n’ibikoresho byo kwandikaho",
    "Ibikoresho by’icyitegererezo, ibyitegererezo by’ibinyabuzima cyangwa ibikoresho bifatika (bitewe n’isomo)",
    ]

    # Matériel pédagogique (sélectionné aléatoirement)
    materials_list_fr = [
    "Tableau noir, craie, effaceur",
    "Papier manille, marqueurs, règle",
    "Équerres, rapporteur, papier millimétré",
    "Ordinateur portable, projecteur, manuel scolaire",
    "Cartes pédagogiques, tableaux, supports visuels",
    "Cahiers, fiches et matériel d’écriture",
    "Maquettes, spécimens ou matériel de manipulation (selon la matière)",
    ]

    materials_list_sw = [
    "Ubao wa kuandikia, chaki, kifutio",
    "Karatasi ya Manila, kalamu za rangi, rula",
    "Pembetatu za kuchorea, prokta, karatasi ya grafu",
    "Kompyuta mpakato, projekta, kitabu cha somo",
    "Kadi za masomo, chati, vifaa vya kuona",
    "Daftari, vipeperushi na vifaa vya kuandikia",
    "Mifano, sampuli au vifaa vya kufundishia (kulingana na somo)",
    ]


    # Decide subject language
    subject_clean = subject.strip().lower()

    is_kinyarwanda = subject_clean == "ikinyarwanda"
    is_french = subject_clean in ["francais", "français", "Francais", "French", "french"]
    is_swahili = subject_clean in ["kiswahili", "swahili"]

    # Select materials based on SUBJECT
    if is_kinyarwanda:
        base_materials = materials_list_rw
    elif is_french:
        base_materials = materials_list_fr
    elif is_swahili:
        base_materials = materials_list_sw
    else:
        base_materials = materials_list_en

    # Randomly select 3 materials
    materials = ", ".join(random.sample(base_materials, 3))

    CBC_GENERAL_OBJECTIVES_EN = [
            "Define and explain key concepts in {lesson_title}.",
            "Demonstrate understanding of {lesson_title} through guided and independent tasks.",
            "Apply knowledge and skills from {lesson_title} to real-life or simulated situations.",
            "Communicate ideas and findings related to {lesson_title} clearly.",
            "Work collaboratively with others during activities related to {lesson_title}.",
            "Analyze information related to {lesson_title} and make appropriate decisions.",
            "Use relevant tools or resources effectively while learning {lesson_title}.",
            "Show creativity and critical thinking in activities related to {lesson_title}.",
            "Reflect on learning experiences related to {lesson_title}.",
            "Demonstrate positive attitudes and responsibility during learning activities."
            ]
    random.seed(f"{lesson_title}-{class_level}")

    selected_en = random.sample(CBC_GENERAL_OBJECTIVES_EN, 2)

    contents_en = {
        "materials": materials,

        # INTRODUCTION
        "introduction_teacher": (
            f"1. Introduce the topic '{lesson_title}' in {subject} by hooking learners with a question or example.\n"
            f"2. Connect the lesson to prior knowledge or real-life situations.\n"
            f"3. Clearly communicate the lesson objectives and expectations."
        ),
        "introduction_learner": (
            "1. Participate actively in brainstorming or responding to teacher prompts.\n"
            f"2. Share what they know about {lesson_title} based on prior experience.\n"
            "3. Listen attentively and prepare for learning tasks."
        ),
        "introduction_generic": (
            f"1. Critical Thinking: Encourage reasoning and curiosity about {lesson_title}.\n"
            "2. Peace & Values Education: Promote respect, patience and collaboration.\n"
            "3. Communication Skills: Foster expression of ideas through discussion."
        ),


        "development_teacher": dev_teacher,
        "development_learner": dev_learner,

        "development_generic": (
            f"1. Collaboration: Work together in groups to explore {lesson_title}.\n"
            f"2. Innovation: Suggest creative solutions or interpretations.\n"
            f"3. Environmental & Social Awareness: Relate the lesson to real-life contexts."
        ),

        # CONCLUSION
        "conclusion_teacher": (
            f"1. Summarize key ideas in {lesson_title}.\n"
            "2. Provide corrective feedback and address misconceptions.\n"
            "3. Assign a reinforcement activity or homework."
        ),
        "conclusion_learner": (
            "1. Share reflections on what they learned.\n"
            "2. Ask final questions to clarify understanding.\n"
            "3. State the main takeaways of the lesson."
        ),
        "conclusion_generic": (
            "1. Lifelong Learning: Encourage application beyond the classroom.\n"
            "2. Integrity: Promote honesty in independent work.\n"
            "3. Teamwork: Appreciate group responsibility and cooperation."
        ),

        # OBJECTIVES
        "objectives": (
            f"By the end of this lesson, learners should be able to:\n"
            f"1. {selected_en[0].format(lesson_title=lesson_title)}\n"
            f"2. {selected_en[1].format(lesson_title=lesson_title)}"
            ),

        # REFERENCES
        "references": (
            f"1. Standard {subject} textbook.\n"
            f"2. Online or digital resources related to {lesson_title}.\n"
            "3. Teacher-prepared notes and reference materials."
        ),

        # ASSESSMENT
        "assessment_methods": (
            "1. Formative assessment through observation and questioning.\n"
            "2. Short quizzes or written exercises.\n"
            "3. Homework or project related to the lesson."
        ),

        "teacher_evaluation": (
            "* Were the learning objectives met by all learners? If yes, At which percentage:.......%\n" 
            "* If not, specify planned instructional changes to address gaps: _________________________________________________________________\n" 
            "_____________________________________________________________________________________ " 
            ),
    }

    CBC_GENERAL_OBJECTIVES_RW = [
    "Sobanura kandi usobanure ibitekerezo nyamukuru biri muri {lesson_title}.",
    "Garagaza kumva neza {lesson_title} binyuze mu bikorwa byayobowe n'ibikorwa byigenga.",
    "Shyira mu bikorwa ubumenyi n'ubushobozi bwakuwe muri {lesson_title} mu buzima busanzwe cyangwa mu bihe byiganyijwe.",
    "Tanga ibitekerezo n'ibyavuye mu bushakashatsi bijyanye na {lesson_title} mu buryo busobanutse.",
    "Korana n’abandi mu bikorwa bijyanye na {lesson_title}.",
    "Sobanura amakuru ajyanye na {lesson_title} kandi ufate ibyemezo bikwiye.",
    "Koresha ibikoresho cyangwa amasoko akwiye mu buryo bwiza mu gihe wiga {lesson_title}.",
    "Garagaza ubuhanzi no gutekereza mu buryo bwimbitse mu bikorwa bijyanye na {lesson_title}.",
    "Tekereza ku masomo wize ajyanye na {lesson_title}.",
    "Garagaza imyitwarire myiza n’inshingano mu gihe cy’ibikorwa byo kwiga."
    ]

    random.seed(f"{lesson_title}-{class_level}")
    selected_rw = random.sample(CBC_GENERAL_OBJECTIVES_RW, 2)


    contents_rw = {
    "materials": materials,

    # INTANGIRIRO
    "introduction_teacher": (
        f"1. Tangira isomo ku ngingo '{lesson_title}' mu isomo rya {subject} ushimishije abanyeshuri ukoresheje ikibazo cyangwa urugero.\n"
        f"2. Huza isomo n’ubumenyi bari basanzwe bafite cyangwa n’ubuzima busanzwe.\n"
        f"3. Sobanura neza intego z’isomo n’ibitegerejwe ku banyeshuri."
    ),
    "introduction_learner": (
        "1. Kugira uruhare rufatika mu gutekereza no gusubiza ibibazo bya mwarimu.\n"
        f"2. Gusangiza ibyo bazi ku ngingo ya {lesson_title} bishingiye ku bunararibonye bwabo.\n"
        "3. Kwitondera no kwitegura imirimo yo kwiga."
    ),
    "introduction_generic": (
        f"1. Gutekereza byimbitse: Gushishikariza gutekereza no kugira amatsiko ku ngingo ya {lesson_title}.\n"
        "2. Amahoro n’indangagaciro: Guteza imbere kubahana, kwihangana no gukorana.\n"
        "3. Ubumenyi bwo gutumanaho: Guteza imbere gusobanura ibitekerezo binyuze mu biganiro."
    ),

    # ITERAMBERE RY’ISOMO

    "development_teacher": dev_teacher,
    "development_learner": dev_learner,

    "development_generic": (
        f"1. Gukorana: Gukorera hamwe mu matsinda mu gusobanukirwa {lesson_title}.\n"
        f"2. Udushya n’udutekerezo dushya: Gutanga ibisubizo bishya cyangwa ibisobanuro byagutse.\n"
        f"3. Kwita ku bidukikije n’imibereho myiza: Guhuza isomo n’ubuzima busanzwe."
    ),

    # UMUSOZO
    "conclusion_teacher": (
        f"1. Gusubiramo ingingo z’ingenzi z’isomo rya {lesson_title}.\n"
        "2. Gutanga ibisobanuro bikosora amakosa no gukemura ibisobanuro bitari byo.\n"
        "3. Gutanga umukoro cyangwa igikorwa cyo gushimangira isomo."
    ),
    "conclusion_learner": (
        "1. Gusangiza abandi ibyo bize.\n"
        "2. Kubaza ibibazo bya nyuma kugira ngo basobanukirwe neza.\n"
        "3. Kugaragaza ingingo nyamukuru bungukiye mu isomo."
    ),
    "conclusion_generic": (
        "1. Kwiga ubuzima bwose: Gushishikariza gukoresha ubumenyi no hanze y’ishuri.\n"
        "2. Ubunyangamugayo: Guteza imbere gukorera mu kuri no kwigenga.\n"
        "3. Gukorera hamwe: Gushima inshingano n’ubufatanye mu itsinda."
    ),

    # INTEGO Z’ISOMO
    "objectives": (
        f"Mu mpera y'iri somo, abanyeshuri bagomba kuba bashoboye:\n"
        f"1. {selected_rw[0].format(lesson_title=lesson_title)}\n"
        f"2. {selected_rw[1].format(lesson_title=lesson_title)}"
    ),


    # INDIRI (REFERENCES)
    "references": (
        f"1. Igitabo gisanzwe cy’isomo rya {subject}.\n"
        f"2. Ibikoresho byo kuri interineti cyangwa ibikoresho by’ikoranabuhanga bijyanye na {lesson_title}.\n"
        "3. Inyandiko n’ibindi bikoresho byateguwe na mwarimu."
    ),

    # ISUZUMA
    "assessment_methods": (
        "1. Isuzuma rikorwa mu gihe cy’isomo binyuze mu kwitegereza no kubaza ibibazo.\n"
        "2. Ibizamini bigufi cyangwa imyitozo yanditse.\n"
        "3. Umukoro wo mu rugo cyangwa umushinga ujyanye n’isomo."
    ),

    "teacher_evaluation": (
        "* Ese intego z’isomo zagezweho ku banyeshuri bose? Niba ari yego, ku rugero rungana gute: .......%\n"
        "* Niba atari byo, sobanura impinduka zizakorwa mu myigishirize kugira ngo hakemurwe icyuho: _________________________________________________________________\n"
        "_____________________________________________________________________________________ "
    ),
}
    CBC_GENERAL_OBJECTIVES_FR = [
    "Définir et expliquer les concepts clés de {lesson_title}.",
    "Montrer la compréhension de {lesson_title} à travers des activités guidées et indépendantes.",
    "Appliquer les connaissances et compétences de {lesson_title} à des situations réelles ou simulées.",
    "Communiquer clairement les idées et résultats liés à {lesson_title}.",
    "Travailler en collaboration avec les autres lors des activités liées à {lesson_title}.",
    "Analyser les informations liées à {lesson_title} et prendre des décisions appropriées.",
    "Utiliser efficacement les outils ou ressources pertinents lors de l'apprentissage de {lesson_title}.",
    "Faire preuve de créativité et de pensée critique dans les activités liées à {lesson_title}.",
    "Réfléchir sur les expériences d'apprentissage liées à {lesson_title}.",
    "Démontrer des attitudes positives et un sens des responsabilités pendant les activités d'apprentissage."
    ]

    random.seed(f"{lesson_title}-{class_level}")
    selected_fr = random.sample(CBC_GENERAL_OBJECTIVES_FR, 2)

    contents_fr = {
    "materials": materials,

    # INTRODUCTION
    "introduction_teacher": (
        f"1. Introduire le thème « {lesson_title} » en {subject} en suscitant l’intérêt des apprenants par une question ou un exemple.\n"
        "2. Relier la leçon aux connaissances antérieures ou à des situations de la vie quotidienne.\n"
        "3. Présenter clairement les objectifs et les attentes de la leçon."
    ),
    "introduction_learner": (
        "1. Participer activement au brainstorming ou répondre aux questions de l’enseignant(e).\n"
        f"2. Partager leurs connaissances sur {lesson_title} à partir de leurs expériences antérieures.\n"
        "3. Écouter attentivement et se préparer aux activités d’apprentissage."
    ),
    "introduction_generic": (
        f"1. Pensée critique : Encourager le raisonnement et la curiosité autour de {lesson_title}.\n"
        "2. Éducation à la paix et aux valeurs : Promouvoir le respect, la patience et la collaboration.\n"
        "3. Compétences de communication : Développer l’expression des idées à travers les échanges."
    ),

    # DÉVELOPPEMENT

    "development_teacher": dev_teacher,
    "development_learner": dev_learner,

    "development_generic": (
        f"1. Collaboration : Travailler en groupes pour explorer {lesson_title}.\n"
        "2. Innovation : Proposer des solutions ou interprétations créatives.\n"
        "3. Sensibilisation environnementale et sociale : Relier la leçon à des contextes réels."
    ),

    # CONCLUSION
    "conclusion_teacher": (
        f"1. Résumer les idées clés de la leçon sur {lesson_title}.\n"
        "2. Fournir un retour correctif et corriger les incompréhensions.\n"
        "3. Donner une activité de renforcement ou des devoirs."
    ),
    "conclusion_learner": (
        "1. Partager leurs réflexions sur les apprentissages réalisés.\n"
        "2. Poser des questions finales pour clarifier leur compréhension.\n"
        "3. Présenter les principaux acquis de la leçon."
    ),
    "conclusion_generic": (
        "1. Apprentissage tout au long de la vie : Encourager l’application des connaissances au-delà de la classe.\n"
        "2. Intégrité : Promouvoir l’honnêteté dans le travail individuel.\n"
        "3. Travail d’équipe : Valoriser la responsabilité collective et la coopération."
    ),

    # OBJECTIFS
    "objectives": (
        f"À la fin de cette leçon, les apprenants doivent être capables de :\n"
        f"1. {selected_fr[0].format(lesson_title=lesson_title)}\n"
        f"2. {selected_fr[1].format(lesson_title=lesson_title)}"
    ),

    # RÉFÉRENCES
    "references": (
        f"1. Manuel scolaire officiel de {subject}.\n"
        f"2. Ressources numériques ou en ligne en lien avec {lesson_title}.\n"
        "3. Notes et supports préparés par l’enseignant(e)."
    ),

    # ÉVALUATION
    "assessment_methods": (
        "1. Évaluation formative par observation et questionnement.\n"
        "2. Courts tests ou exercices écrits.\n"
        "3. Devoirs ou projets en lien avec la leçon."
    ),

    "teacher_evaluation": (
        "* Les objectifs d’apprentissage ont-ils été atteints par tous les apprenants ? "
        "Si oui, à quel pourcentage : .......%\n"
        "* Si non, préciser les ajustements pédagogiques prévus pour remédier aux difficultés :\n"
        "_________________________________________________________________________________\n"
        "_________________________________________________________________________________"
    ),
}

    CBC_GENERAL_OBJECTIVES_SW = [
    "Tambua na elezea dhana kuu za {lesson_title}.",
    "Onyesha uelewa wa {lesson_title} kupitia shughuli zilizopangiliwa na za kujitegemea.",
    "Tumia maarifa na ujuzi wa {lesson_title} katika hali halisi au zilizotengenezwa mfano.",
    "Toa mawazo na matokeo yanayohusiana na {lesson_title} kwa uwazi.",
    "Fanya kazi kwa ushirikiano na wengine wakati wa shughuli zinazohusiana na {lesson_title}.",
    "Chambua taarifa zinazohusiana na {lesson_title} na fanya maamuzi yanayofaa.",
    "Tumia zana au rasilimali zinazohusika kwa ufanisi wakati wa kujifunza {lesson_title}.",
    "Onyesha ubunifu na fikra za kina katika shughuli zinazohusiana na {lesson_title}.",
    "Fikiria juu ya uzoefu wa kujifunza unaohusiana na {lesson_title}.",
    "Onyesha mtazamo mzuri na uwajibikaji wakati wa shughuli za kujifunza."
    ]

    random.seed(f"{lesson_title}-{class_level}")
    selected_sw = random.sample(CBC_GENERAL_OBJECTIVES_SW, 2)

    contents_sw = {
    "materials": materials,

    # UTANGULIZI
    "introduction_teacher": (
        f"1. Kutambulisha mada '{lesson_title}' katika somo la {subject} kwa kuwaamsha wanafunzi kupitia swali au mfano.\n"
        "2. Kuunganisha somo na maarifa ya awali au hali halisi za maisha.\n"
        "3. Kueleza wazi malengo ya somo na matarajio."
    ),
    "introduction_learner": (
        "1. Kushiriki kikamilifu katika mjadala au kujibu maswali ya mwalimu.\n"
        f"2. Kushirikisha wanachojua kuhusu {lesson_title} kulingana na uzoefu wao wa awali.\n"
        "3. Kusikiliza kwa makini na kujiandaa kwa shughuli za kujifunza."
    ),
    "introduction_generic": (
        f"1. Ufikiri wa Kina: Kuhamasisha hoja na udadisi kuhusu {lesson_title}.\n"
        "2. Elimu ya Amani na Maadili: Kukuza heshima, subira na ushirikiano.\n"
        "3. Ujuzi wa Mawasiliano: Kukuza utoaji wa mawazo kupitia majadiliano."
    ),

    # MAENDELEO (maalum kwa somo au chaguo-msingi)

    "development_teacher": dev_teacher,
    "development_learner": dev_learner,

    "development_generic": (
        f"1. Ushirikiano: Kufanya kazi kwa pamoja katika vikundi kuchunguza {lesson_title}.\n"
        "2. Ubunifu: Kupendekeza suluhisho au tafsiri bunifu.\n"
        "3. Uelewa wa Mazingira na Jamii: Kuhusisha somo na mazingira halisi ya maisha."
    ),

    # HITIMISHO
    "conclusion_teacher": (
        f"1. Kufupisha mawazo muhimu katika {lesson_title}.\n"
        "2. Kutoa mrejesho wa marekebisho na kushughulikia makosa ya uelewa.\n"
        "3. Kutoa kazi ya nyumbani au shughuli ya kuimarisha somo."
    ),
    "conclusion_learner": (
        "1. Kushiriki tafakari kuhusu walichojifunza.\n"
        "2. Kuuliza maswali ya mwisho ili kufafanua uelewa.\n"
        "3. Kueleza mambo muhimu waliyojifunza katika somo."
    ),
    "conclusion_generic": (
        "1. Kujifunza Maisha Yote: Kuhamasisha matumizi ya maarifa nje ya darasa.\n"
        "2. Uadilifu: Kukuza uaminifu katika kazi za mtu binafsi.\n"
        "3. Kazi ya Pamoja: Kuthamini uwajibikaji na ushirikiano wa kikundi."
    ),

    # MALENGO
    "objectives": (
        f"Mwisho wa somo hili, wanafunzi wanapaswa kuwa na uwezo wa:\n"
        f"1. {selected_sw[0].format(lesson_title=lesson_title)}\n"
        f"2. {selected_sw[1].format(lesson_title=lesson_title)}"
        ),
    # MAREJEO
    "references": (
        f"1. Kitabu cha kawaida cha somo la {subject}.\n"
        f"2. Rasilimali za mtandaoni au kidijitali zinazohusiana na {lesson_title}.\n"
        "3. Noti na marejeo yaliyoandaliwa na mwalimu."
    ),

    # TATHMINI
    "assessment_methods": (
        "1. Tathmini endelevu kupitia uangalizi na maswali.\n"
        "2. Maswali mafupi au mazoezi ya maandishi.\n"
        "3. Kazi ya nyumbani au mradi unaohusiana na somo."
    ),

    "teacher_evaluation": (
        "* Je, malengo ya somo yalifikiwa na wanafunzi wote? Ikiwa ndiyo, kwa asilimia gani:.......%\n"
        "* Ikiwa hapana, eleza mabadiliko ya ufundishaji yaliyopangwa ili kushughulikia mapungufu: _________________________________________________________________\n"
        "_____________________________________________________________________________________ "
    ),
}

    if is_kinyarwanda:
        final_contents = contents_rw
    elif is_french:
        final_contents = contents_fr
    elif is_swahili:
        final_contents = contents_sw
    else:
        final_contents = contents_en


    # =======================
    # BUILD FULL LESSON PLAN
    # =======================
    return final_contents