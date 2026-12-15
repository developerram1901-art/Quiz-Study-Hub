
const $ = (id) => document.getElementById(id);
$("year").textContent = new Date().getFullYear();

const translations = {
  en: {
    language: "Language", eyebrow: "YOUR FUTURE STARTS WITH SELF-DISCOVERY",
    heroTitle: 'Discover a career that fits <span>you.</span>',
    heroText: "Answer thoughtful questions about your education, interests, skills and goals. Get explainable career suggestions and learning pathways.",
    points: ["✓ Detailed assessment", "✓ Top 5 career matches", "✓ Private in your browser"],
    privacy: "Your answers are processed locally in this browser. This website does not save or upload your assessment answers.",
    assessment: "PERSONALIZED ASSESSMENT", title: "Tell us about yourself",
    intro: "Complete each section to receive your career report.",
    back: "← Back", next: "Continue →", finish: "Generate my report →",
    hint: "You can go back and change your answers at any time.",
    resultsEyebrow: "YOUR CAREER COMPASS REPORT", resultsTitle: "Your career matches",
    resultsIntro: "These options are based on the answers you provided.",
    download: "⬇ Download report (.txt)", print: "Print / Save as PDF", restart: "Start again",
    resources: "EXPLORE FURTHER", resourcesTitle: "Official career resources",
    ncs: "Government of India career, skill and employment information ↗",
    ncert: "Career guidance resources and career cards ↗",
    cbse: "Official education and student guidance updates ↗",
    skill: "Explore skills and learning opportunities ↗",
    footer: "Explore your interests. Build your future.",
    disclaimer: "This is an educational, rule-based guidance tool, not a validated psychometric test or a guarantee of admission, employment or career success. Check current eligibility, fees and entrance requirements with official institutions. Discuss important decisions with a trusted adult, teacher or qualified career counsellor.",
    stepNames: ["Basic profile", "Education", "Interests", "Skills & aptitude", "Work preferences", "Goals"],
    sectionDesc: "Choose the answers that describe you best. There are no right or wrong answers.",
    class: "Current education level", stream: "Current / preferred stream",
    marks: "Recent academic performance (optional)", favorite: "Subjects you enjoy",
    difficult: "Subjects you find challenging (optional)", interest: "Career areas that interest you",
    activities: "Activities you enjoy (choose up to 5)", skills: "Rate your current confidence in these skills",
    style: "How do you prefer to work?", study: "How much further study are you open to?",
    environment: "Preferred work environment", goal: "What matters most in a future career?",
    sector: "Preferred sector (optional)", location: "Study location preference",
    budget: "Education budget preference (optional)", dream: "Any career you already have in mind? (optional)",
    ageNote: "You do not need to enter your name, exact age, phone number or address.",
    classes: ["Class 9", "Class 10", "Class 11", "Class 12", "12th completed", "College / university", "Graduate / other"],
    streams: ["Not decided", "Science - PCM", "Science - PCB", "Science - PCMB", "Commerce", "Arts / Humanities", "Vocational / ITI / Diploma", "College - other"],
    marksList: ["Prefer not to say", "Below 50%", "50–59%", "60–69%", "70–79%", "80–89%", "90% and above"],
    subjects: ["Mathematics", "Science", "Biology", "Physics", "Chemistry", "Computer / IT", "English / Languages", "Social Science", "Economics", "Accountancy", "Business Studies", "Art / Design", "Physical Education"],
    interests: ["Technology & computers", "Healthcare & life sciences", "Business & entrepreneurship", "Finance & accounting", "Teaching & education", "Art, design & media", "Law & public service", "Science & research", "Engineering & machines", "Environment & agriculture", "Psychology & helping people", "Hospitality & travel"],
    activities: ["Solving puzzles or logical problems", "Building or fixing things", "Helping or caring for people", "Explaining or teaching", "Drawing, designing or creating", "Organising events or leading a team", "Working with numbers or data", "Exploring nature or doing experiments", "Writing, speaking or storytelling", "Planning a business or project"],
    skillNames: ["Logical reasoning", "Mathematics & numerical confidence", "Communication", "Creativity & design", "Problem solving", "Teamwork", "Digital / computer skills", "Practical / hands-on skills", "Research & curiosity"],
    skillLow: "Need practice", skillMid: "Developing", skillHigh: "Confident",
    styles: ["Mostly independently", "Mostly in a team", "A mix of both", "Not sure yet"],
    studyList: ["Short courses / up to 1 year", "2–3 years", "4–5 years", "5+ years if needed", "Not sure yet"],
    environments: ["Office / professional setting", "Lab / research setting", "Hospital / healthcare setting", "Outdoor / field work", "Creative / studio setting", "Remote / flexible work", "Public service / community"],
    goals: ["Helping people / social impact", "Innovation and discovery", "Stable career", "Creativity and expression", "Leadership and business", "Good work-life balance", "Working with technology", "Working in public service"],
    sectors: ["No preference", "Government / public sector", "Private sector", "Self-employment / business", "Research / education", "Not sure"],
    locations: ["My town / nearby", "Within my state", "Anywhere in India", "Open to studying abroad", "Not decided"],
    budgets: ["Prefer low-cost / scholarship options", "Moderate budget", "Flexible depending on course", "Need financial guidance", "Prefer not to say"],
    choose: "Select an option", optional: "Optional", selectAtLeast: "Please complete the required questions before continuing.",
    match: "match", why: "Why this may fit", pathway: "Possible course pathway",
    strengths: "Potential strengths", improve: "Skills to develop", profile: "Your assessment snapshot",
    based: "Based on your answers", notEnough: "Your answers show an exploratory profile. Consider trying short projects and speaking with teachers to learn more about your preferences.",
    scoreLabel: "Confidence rating", reportTitle: "CAREER COMPASS - PERSONAL CAREER REPORT",
    classLabel: "Education level", streamLabel: "Stream", interestsLabel: "Interests",
    subjectLabel: "Enjoyed subjects", noAnswer: "Not provided",
    noMatches: "No strong match was found. Explore the options below as starting points and consider speaking with a career counsellor."
  },
  hi: {
    language: "भाषा", eyebrow: "अपनी रुचि पहचानें, अपना भविष्य चुनें",
    heroTitle: 'अपने लिए सही करियर <span>खोजें।</span>',
    heroText: "अपनी पढ़ाई, रुचियों, कौशल और लक्ष्यों से जुड़े सवालों के जवाब दें। जानें आपके लिए कौन-से करियर विकल्प विचार करने योग्य हैं।",
    points: ["✓ विस्तृत मूल्यांकन", "✓ शीर्ष 5 करियर सुझाव", "✓ आपके ब्राउज़र में निजी"],
    privacy: "आपके उत्तर इसी ब्राउज़र में प्रोसेस होते हैं। वेबसाइट आपके उत्तरों को सेव या अपलोड नहीं करती।",
    assessment: "आपके लिए विशेष मूल्यांकन", title: "अपने बारे में बताएं",
    intro: "अपनी करियर रिपोर्ट पाने के लिए सभी सेक्शन पूरे करें।",
    back: "← वापस", next: "आगे बढ़ें →", finish: "मेरी रिपोर्ट बनाएं →",
    hint: "आप किसी भी समय वापस जाकर अपने उत्तर बदल सकते हैं।",
    resultsEyebrow: "आपकी करियर कम्पास रिपोर्ट", resultsTitle: "आपके करियर सुझाव",
    resultsIntro: "ये सुझाव आपके दिए गए उत्तरों पर आधारित हैं।",
    download: "⬇ रिपोर्ट डाउनलोड करें (.txt)", print: "प्रिंट / PDF सेव करें", restart: "फिर से शुरू करें",
    resources: "आगे जानकारी प्राप्त करें", resourcesTitle: "आधिकारिक करियर संसाधन",
    ncs: "भारत सरकार की करियर, कौशल और रोजगार जानकारी ↗",
    ncert: "करियर गाइडेंस सामग्री और करियर कार्ड ↗",
    cbse: "आधिकारिक शिक्षा और विद्यार्थी मार्गदर्शन अपडेट ↗",
    skill: "कौशल और सीखने के अवसर देखें ↗",
    footer: "अपनी रुचि पहचानें। अपना भविष्य बनाएं।",
    disclaimer: "यह एक शैक्षिक, नियम-आधारित मार्गदर्शन टूल है। यह प्रमाणित मनोवैज्ञानिक परीक्षण नहीं है और प्रवेश, नौकरी या करियर सफलता की गारंटी नहीं देता। पात्रता, फीस और प्रवेश परीक्षा की जानकारी संबंधित संस्थान से जांचें। महत्वपूर्ण निर्णय शिक्षक, अभिभावक या योग्य करियर काउंसलर से चर्चा करके लें।",
    stepNames: ["मूल जानकारी", "शिक्षा", "रुचियां", "कौशल और क्षमता", "काम की पसंद", "लक्ष्य"],
    sectionDesc: "वे उत्तर चुनें जो आपको सबसे अच्छे से बताते हैं। कोई उत्तर सही या गलत नहीं है।",
    class: "वर्तमान शिक्षा स्तर", stream: "वर्तमान / पसंदीदा स्ट्रीम",
    marks: "हाल का शैक्षणिक प्रदर्शन (वैकल्पिक)", favorite: "आपको पसंदीदा विषय",
    difficult: "जिन विषयों में कठिनाई होती है (वैकल्पिक)", interest: "आपकी रुचि के करियर क्षेत्र",
    activities: "आपको पसंद आने वाली गतिविधियां (अधिकतम 5)", skills: "इन कौशलों में अपने आत्मविश्वास का स्तर बताएं",
    style: "आप किस तरह काम करना पसंद करते हैं?", study: "आप आगे कितनी पढ़ाई करना चाहेंगे?",
    environment: "आपका पसंदीदा कार्य वातावरण", goal: "भविष्य के करियर में सबसे जरूरी क्या है?",
    sector: "पसंदीदा क्षेत्र (वैकल्पिक)", location: "पढ़ाई के लिए स्थान की पसंद",
    budget: "शिक्षा बजट की पसंद (वैकल्पिक)", dream: "क्या आपके मन में पहले से कोई करियर है? (वैकल्पिक)",
    ageNote: "नाम, सही उम्र, फोन नंबर या पता देने की जरूरत नहीं है।",
    classes: ["कक्षा 9", "कक्षा 10", "कक्षा 11", "कक्षा 12", "12वीं पूरी", "कॉलेज / विश्वविद्यालय", "स्नातक / अन्य"],
    streams: ["अभी तय नहीं", "विज्ञान - PCM", "विज्ञान - PCB", "विज्ञान - PCMB", "कॉमर्स", "कला / मानविकी", "व्यावसायिक / ITI / डिप्लोमा", "कॉलेज - अन्य"],
    marksList: ["बताना नहीं चाहते", "50% से कम", "50–59%", "60–69%", "70–79%", "80–89%", "90% या अधिक"],
    subjects: ["गणित", "विज्ञान", "जीव विज्ञान", "भौतिक विज्ञान", "रसायन विज्ञान", "कंप्यूटर / IT", "अंग्रेजी / भाषाएं", "सामाजिक विज्ञान", "अर्थशास्त्र", "अकाउंटेंसी", "बिजनेस स्टडीज", "कला / डिजाइन", "शारीरिक शिक्षा"],
    interests: ["टेक्नोलॉजी और कंप्यूटर", "स्वास्थ्य और जीवन विज्ञान", "व्यवसाय और उद्यमिता", "वित्त और लेखांकन", "शिक्षण और शिक्षा", "कला, डिजाइन और मीडिया", "कानून और लोक सेवा", "विज्ञान और अनुसंधान", "इंजीनियरिंग और मशीनें", "पर्यावरण और कृषि", "मनोविज्ञान और लोगों की मदद", "हॉस्पिटैलिटी और यात्रा"],
    activities: ["पहेलियां या तार्किक सवाल हल करना", "चीजें बनाना या ठीक करना", "लोगों की मदद या देखभाल करना", "समझाना या पढ़ाना", "चित्र बनाना, डिजाइन या रचनात्मक काम", "कार्यक्रम आयोजित करना या टीम का नेतृत्व", "नंबर या डेटा के साथ काम", "प्रकृति देखना या प्रयोग करना", "लिखना, बोलना या कहानी सुनाना", "व्यवसाय या प्रोजेक्ट की योजना बनाना"],
    skillNames: ["तार्किक सोच", "गणित और संख्यात्मक आत्मविश्वास", "संवाद कौशल", "रचनात्मकता और डिजाइन", "समस्या समाधान", "टीमवर्क", "डिजिटल / कंप्यूटर कौशल", "व्यावहारिक / हाथों से काम", "अनुसंधान और जिज्ञासा"],
    skillLow: "अभ्यास की जरूरत", skillMid: "सीख रहे हैं", skillHigh: "आत्मविश्वास है",
    styles: ["अधिकतर अकेले", "अधिकतर टीम में", "दोनों का मिश्रण", "अभी निश्चित नहीं"],
    studyList: ["छोटे कोर्स / 1 साल तक", "2–3 साल", "4–5 साल", "जरूरत हो तो 5+ साल", "अभी निश्चित नहीं"],
    environments: ["ऑफिस / पेशेवर माहौल", "लैब / अनुसंधान", "अस्पताल / स्वास्थ्य सेवा", "बाहरी / फील्ड वर्क", "रचनात्मक / स्टूडियो", "रिमोट / लचीला काम", "लोक सेवा / समुदाय"],
    goals: ["लोगों की मदद / सामाजिक प्रभाव", "नवाचार और खोज", "स्थिर करियर", "रचनात्मकता और अभिव्यक्ति", "नेतृत्व और व्यवसाय", "काम और निजी जीवन में संतुलन", "टेक्नोलॉजी के साथ काम", "लोक सेवा में काम"],
    sectors: ["कोई विशेष पसंद नहीं", "सरकारी / सार्वजनिक क्षेत्र", "निजी क्षेत्र", "स्वरोजगार / व्यवसाय", "अनुसंधान / शिक्षा", "अभी निश्चित नहीं"],
    locations: ["अपने शहर / आसपास", "अपने राज्य में", "भारत में कहीं भी", "विदेश में पढ़ने के लिए तैयार", "अभी तय नहीं"],
    budgets: ["कम खर्च / छात्रवृत्ति विकल्प", "मध्यम बजट", "कोर्स के अनुसार लचीला", "आर्थिक मार्गदर्शन चाहिए", "बताना नहीं चाहते"],
    choose: "एक विकल्प चुनें", optional: "वैकल्पिक", selectAtLeast: "आगे बढ़ने से पहले जरूरी सवाल पूरे करें।",
    match: "मैच", why: "यह आपके लिए क्यों उपयुक्त हो सकता है", pathway: "संभावित कोर्स मार्ग",
    strengths: "संभावित खूबियां", improve: "जिन कौशलों को विकसित करें", profile: "आपकी मूल्यांकन जानकारी",
    based: "आपके उत्तरों के आधार पर", notEnough: "आपके उत्तरों से अभी खोज की स्थिति दिखती है। छोटे प्रोजेक्ट आजमाएं और अपनी पसंद समझने के लिए शिक्षकों से बात करें।",
    scoreLabel: "मैच स्कोर", reportTitle: "करियर कम्पास - व्यक्तिगत करियर रिपोर्ट",
    classLabel: "शिक्षा स्तर", streamLabel: "स्ट्रीम", interestsLabel: "रुचियां",
    subjectLabel: "पसंदीदा विषय", noAnswer: "जानकारी नहीं दी",
    noMatches: "कोई बहुत मजबूत मैच नहीं मिला। नीचे दिए गए विकल्पों को शुरुआती जानकारी मानें और करियर काउंसलर से चर्चा करें।"
  },
  mr: {
    language: "भाषा", eyebrow: "स्वतःला ओळखा, भविष्याचा मार्ग शोधा",
    heroTitle: 'तुमच्यासाठी योग्य करिअर <span>शोधा.</span>',
    heroText: "तुमचे शिक्षण, आवडी, कौशल्ये आणि ध्येयांबद्दल प्रश्नांची उत्तरे द्या. तुमच्यासाठी योग्य ठरू शकणारे करिअर पर्याय जाणून घ्या.",
    points: ["✓ सविस्तर मूल्यांकन", "✓ सर्वोत्तम 5 करिअर पर्याय", "✓ ब्राउझरमध्ये सुरक्षित"],
    privacy: "तुमची उत्तरे याच ब्राउझरमध्ये प्रक्रिया केली जातात. वेबसाइट ती सेव्ह किंवा अपलोड करत नाही.",
    assessment: "वैयक्तिक मूल्यांकन", title: "तुमच्याबद्दल सांगा",
    intro: "करिअर अहवाल मिळवण्यासाठी सर्व विभाग पूर्ण करा.",
    back: "← मागे", next: "पुढे जा →", finish: "माझा अहवाल तयार करा →",
    hint: "तुम्ही कधीही मागे जाऊन उत्तरे बदलू शकता.",
    resultsEyebrow: "तुमचा करिअर कम्पास अहवाल", resultsTitle: "तुमच्यासाठी करिअर पर्याय",
    resultsIntro: "हे पर्याय तुम्ही दिलेल्या उत्तरांवर आधारित आहेत.",
    download: "⬇ अहवाल डाउनलोड करा (.txt)", print: "प्रिंट / PDF सेव्ह करा", restart: "पुन्हा सुरू करा",
    resources: "अधिक माहिती मिळवा", resourcesTitle: "अधिकृत करिअर संसाधने",
    ncs: "भारत सरकारची करिअर, कौशल्य आणि रोजगार माहिती ↗",
    ncert: "करिअर मार्गदर्शन आणि करिअर कार्ड्स ↗",
    cbse: "अधिकृत शिक्षण आणि विद्यार्थी मार्गदर्शन अपडेट्स ↗",
    skill: "कौशल्य आणि शिकण्याच्या संधी शोधा ↗",
    footer: "आवडी ओळखा. भविष्य घडवा.",
    disclaimer: "हे शैक्षणिक, नियम-आधारित मार्गदर्शन साधन आहे. ही प्रमाणित मानसशास्त्रीय चाचणी नाही आणि प्रवेश, नोकरी किंवा करिअर यशाची हमी देत नाही. पात्रता, शुल्क आणि प्रवेश परीक्षांची माहिती अधिकृत संस्थांकडून तपासा. महत्त्वाचे निर्णय शिक्षक, पालक किंवा पात्र करिअर समुपदेशकाशी चर्चा करून घ्या.",
    stepNames: ["मूलभूत माहिती", "शिक्षण", "आवडी", "कौशल्ये आणि क्षमता", "कामाची पद्धत", "ध्येय"],
    sectionDesc: "तुमचे वर्णन करणारी उत्तरे निवडा. कोणतेही उत्तर बरोबर किंवा चूक नाही.",
    class: "सध्याचा शिक्षण स्तर", stream: "सध्याची / आवडती शाखा",
    marks: "अलीकडील शैक्षणिक कामगिरी (पर्यायी)", favorite: "आवडणारे विषय",
    difficult: "कठीण वाटणारे विषय (पर्यायी)", interest: "आवडणारी करिअर क्षेत्रे",
    activities: "आवडणाऱ्या कृती (जास्तीत जास्त 5)", skills: "या कौशल्यांमधील तुमचा आत्मविश्वास निवडा",
    style: "तुम्हाला कशा प्रकारे काम करायला आवडते?", study: "पुढे किती शिक्षण घेण्याची तयारी आहे?",
    environment: "आवडते कामाचे वातावरण", goal: "भविष्यातील करिअरमध्ये सर्वात महत्त्वाचे काय?",
    sector: "आवडते क्षेत्र (पर्यायी)", location: "शिक्षणासाठी ठिकाणाची पसंती",
    budget: "शिक्षणासाठी बजेटची पसंती (पर्यायी)", dream: "आधीपासून एखादे करिअर मनात आहे का? (पर्यायी)",
    ageNote: "नाव, अचूक वय, फोन नंबर किंवा पत्ता देण्याची गरज नाही.",
    classes: ["इयत्ता 9वी", "इयत्ता 10वी", "इयत्ता 11वी", "इयत्ता 12वी", "12वी पूर्ण", "महाविद्यालय / विद्यापीठ", "पदवीधर / इतर"],
    streams: ["अजून ठरवलेले नाही", "विज्ञान - PCM", "विज्ञान - PCB", "विज्ञान - PCMB", "वाणिज्य", "कला / मानवविद्या", "व्यावसायिक / ITI / डिप्लोमा", "महाविद्यालय - इतर"],
    marksList: ["सांगू इच्छित नाही", "50% पेक्षा कमी", "50–59%", "60–69%", "70–79%", "80–89%", "90% किंवा अधिक"],
    subjects: ["गणित", "विज्ञान", "जीवशास्त्र", "भौतिकशास्त्र", "रसायनशास्त्र", "संगणक / IT", "इंग्रजी / भाषा", "सामाजिक शास्त्रे", "अर्थशास्त्र", "लेखाशास्त्र", "व्यवसाय अभ्यास", "कला / डिझाइन", "शारीरिक शिक्षण"],
    interests: ["तंत्रज्ञान आणि संगणक", "आरोग्य आणि जीवन विज्ञान", "व्यवसाय आणि उद्योजकता", "वित्त आणि लेखा", "शिक्षण आणि अध्यापन", "कला, डिझाइन आणि मीडिया", "कायदा आणि सार्वजनिक सेवा", "विज्ञान आणि संशोधन", "अभियांत्रिकी आणि यंत्रे", "पर्यावरण आणि शेती", "मानसशास्त्र आणि मदतकार्य", "आतिथ्य आणि प्रवास"],
    activities: ["कोडी किंवा तर्कशक्तीचे प्रश्न सोडवणे", "वस्तू तयार करणे किंवा दुरुस्त करणे", "लोकांना मदत किंवा काळजी घेणे", "समजावून सांगणे किंवा शिकवणे", "चित्रकला, डिझाइन किंवा निर्मिती", "कार्यक्रम आयोजित करणे किंवा नेतृत्व", "आकडे किंवा डेटासह काम", "निसर्गाचा अभ्यास किंवा प्रयोग", "लेखन, बोलणे किंवा गोष्ट सांगणे", "व्यवसाय किंवा प्रकल्पाचे नियोजन"],
    skillNames: ["तार्किक विचार", "गणित आणि संख्यात्मक आत्मविश्वास", "संवाद कौशल्य", "सर्जनशीलता आणि डिझाइन", "समस्या सोडवणे", "संघकार्य", "डिजिटल / संगणक कौशल्य", "व्यावहारिक कौशल्ये", "संशोधन आणि जिज्ञासा"],
    skillLow: "अधिक सराव हवा", skillMid: "विकसित होत आहे", skillHigh: "आत्मविश्वास आहे",
    styles: ["बहुतेक स्वतःहून", "बहुतेक संघात", "दोन्हींचा समतोल", "अजून ठरलेले नाही"],
    studyList: ["लघु अभ्यासक्रम / 1 वर्षापर्यंत", "2–3 वर्षे", "4–5 वर्षे", "गरजेनुसार 5+ वर्षे", "अजून ठरलेले नाही"],
    environments: ["कार्यालय / व्यावसायिक वातावरण", "प्रयोगशाळा / संशोधन", "रुग्णालय / आरोग्य सेवा", "बाहेरील / क्षेत्रीय काम", "सर्जनशील / स्टुडिओ", "रिमोट / लवचिक काम", "सार्वजनिक सेवा / समुदाय"],
    goals: ["लोकांना मदत / सामाजिक परिणाम", "नवकल्पना आणि शोध", "स्थिर करिअर", "सर्जनशीलता आणि अभिव्यक्ती", "नेतृत्व आणि व्यवसाय", "काम आणि जीवनाचा समतोल", "तंत्रज्ञानासोबत काम", "सार्वजनिक सेवेत काम"],
    sectors: ["विशेष पसंती नाही", "सरकारी / सार्वजनिक क्षेत्र", "खाजगी क्षेत्र", "स्वयंरोजगार / व्यवसाय", "संशोधन / शिक्षण", "अजून ठरलेले नाही"],
    locations: ["माझे शहर / जवळपास", "माझ्या राज्यात", "भारतात कुठेही", "परदेशात शिकण्याची तयारी", "अजून ठरवलेले नाही"],
    budgets: ["कमी खर्च / शिष्यवृत्ती पर्याय", "मध्यम बजेट", "अभ्यासक्रमानुसार लवचिक", "आर्थिक मार्गदर्शन हवे", "सांगू इच्छित नाही"],
    choose: "पर्याय निवडा", optional: "पर्यायी", selectAtLeast: "पुढे जाण्यापूर्वी आवश्यक प्रश्न पूर्ण करा.",
    match: "जुळणी", why: "हे तुमच्यासाठी का योग्य असू शकते", pathway: "संभाव्य अभ्यासक्रम मार्ग",
    strengths: "संभाव्य बलस्थाने", improve: "विकसित करावयाची कौशल्ये", profile: "तुमच्या मूल्यांकनाचा सारांश",
    based: "तुमच्या उत्तरांवर आधारित", notEnough: "तुमच्या उत्तरांवरून अजून शोध घेण्याची गरज दिसते. छोटे प्रकल्प करून पाहा आणि शिक्षकांशी चर्चा करा.",
    scoreLabel: "जुळणी गुण", reportTitle: "करिअर कम्पास - वैयक्तिक करिअर अहवाल",
    classLabel: "शिक्षण स्तर", streamLabel: "शाखा", interestsLabel: "आवडी",
    subjectLabel: "आवडते विषय", noAnswer: "माहिती दिलेली नाही",
    noMatches: "खूप मजबूत जुळणी आढळली नाही. खालील पर्याय सुरुवातीचे मार्गदर्शन म्हणून पहा आणि करिअर समुपदेशकाशी चर्चा करा."
  }
};

const careerData = [
  {
    id:"tech", icon:"💻", name:["Software Developer / IT Professional","सॉफ्टवेयर डेवलपर / IT प्रोफेशनल","सॉफ्टवेअर डेव्हलपर / IT व्यावसायिक"],
    desc:["Builds software, websites, apps and digital solutions.","सॉफ्टवेयर, वेबसाइट, ऐप और डिजिटल समाधान बनाना।","सॉफ्टवेअर, वेबसाइट, अॅप आणि डिजिटल उपाय तयार करणे."],
    interests:[0], skills:[0,1,4,6], subjects:[0,5], activities:[0,1,6],
    reasons:["Technology interest","Logical and problem-solving skills","Computer or mathematics interest"],
    path:["After Class 10: choose a suitable stream, often Science/Maths or an available vocational route.","After Class 12: explore B.Tech / B.E. (CSE/IT), BCA, B.Sc. Computer Science or recognised diploma routes.","Build programming, problem-solving and project skills. Check each institution's eligibility."],
    next:["10वीं के बाद: उपलब्ध विकल्पों के अनुसार स्ट्रीम चुनें; गणित और कंप्यूटर उपयोगी हो सकते हैं।","12वीं के बाद: B.Tech / B.E. (CSE/IT), BCA, B.Sc. Computer Science या मान्यता प्राप्त डिप्लोमा विकल्प देखें।","प्रोग्रामिंग, समस्या समाधान और प्रोजेक्ट कौशल विकसित करें। संस्थान की पात्रता जांचें।"],
    mr:["10वी नंतर: उपलब्ध पर्यायांनुसार शाखा निवडा; गणित आणि संगणक उपयुक्त ठरू शकतात.","12वी नंतर: B.Tech / B.E. (CSE/IT), BCA, B.Sc. Computer Science किंवा मान्यताप्राप्त डिप्लोमा पर्याय तपासा.","प्रोग्रामिंग, समस्या सोडवणे आणि प्रकल्प कौशल्ये विकसित करा. संस्थेची पात्रता तपासा."]
  },
  {
    id:"health", icon:"🩺", name:["Healthcare / Life Sciences","स्वास्थ्य सेवा / जीवन विज्ञान","आरोग्य सेवा / जीवन विज्ञान"],
    desc:["Supports health, diagnosis, patient care or biological research.","स्वास्थ्य, जांच, मरीजों की देखभाल या जैविक अनुसंधान से जुड़े कार्य।","आरोग्य, निदान, रुग्णसेवा किंवा जैविक संशोधनाशी संबंधित काम."],
    interests:[1], skills:[2,4,8], subjects:[1,2,3,4], activities:[2,7],
    reasons:["Interest in healthcare or biology","Helping and caring orientation","Science and research interest"],
    path:["After Class 10: consider the subjects required for your intended health course.","After Class 12: depending on the role, explore MBBS, BDS, B.Sc. Nursing, allied health, pharmacy or life-science programmes.","NEET-UG is required for specified medical courses; other programmes have their own rules. Verify official notices."],
    next:["10वीं के बाद: चुने हुए स्वास्थ्य कोर्स के लिए जरूरी विषयों की योजना बनाएं।","12वीं के बाद: करियर के अनुसार MBBS, BDS, B.Sc. Nursing, Allied Health, Pharmacy या Life Science कोर्स देखें।","कुछ मेडिकल कोर्स के लिए NEET-UG जरूरी है; अन्य कोर्स के नियम अलग हो सकते हैं। आधिकारिक सूचना जांचें।"],
    mr:["10वी नंतर: निवडलेल्या आरोग्य अभ्यासक्रमासाठी आवश्यक विषयांची योजना करा.","12वी नंतर: करिअरनुसार MBBS, BDS, B.Sc. Nursing, Allied Health, Pharmacy किंवा Life Science अभ्यासक्रम तपासा.","काही वैद्यकीय अभ्यासक्रमांसाठी NEET-UG आवश्यक आहे; इतर अभ्यासक्रमांचे नियम वेगळे असतात. अधिकृत सूचना तपासा."]
  },
  {
    id:"business", icon:"📈", name:["Business / Entrepreneurship","व्यवसाय / उद्यमिता","व्यवसाय / उद्योजकता"],
    desc:["Plans products, services, teams or new business ideas.","उत्पाद, सेवाओं, टीम या नए व्यवसाय की योजना बनाना।","उत्पादने, सेवा, संघ किंवा नवीन व्यवसाय कल्पनांचे नियोजन."],
    interests:[2], skills:[2,3,4,5], subjects:[8,9,10], activities:[5,9],
    reasons:["Business and enterprise interest","Planning, communication or leadership","Interest in economics or business subjects"],
    path:["After Class 10: Commerce can be useful, but several routes remain open.","After Class 12: explore BBA, B.Com, economics, management or entrepreneurship programmes.","Try supervised projects, budgeting exercises and communication practice."],
    next:["10वीं के बाद: कॉमर्स उपयोगी विकल्प हो सकता है, लेकिन अन्य रास्ते भी खुले रहते हैं।","12वीं के बाद: BBA, B.Com, Economics, Management या Entrepreneurship कोर्स देखें।","छोटे प्रोजेक्ट, बजट बनाने और संवाद कौशल का अभ्यास करें।"],
    mr:["10वी नंतर: वाणिज्य शाखा उपयुक्त ठरू शकते; इतर मार्गही खुले असतात.","12वी नंतर: BBA, B.Com, Economics, Management किंवा Entrepreneurship अभ्यासक्रम तपासा.","लहान प्रकल्प, बजेट नियोजन आणि संवाद कौशल्यांचा सराव करा."]
  },
  {
    id:"finance", icon:"💰", name:["Finance / Accounting","वित्त / लेखांकन","वित्त / लेखाशास्त्र"],
    desc:["Works with financial records, budgets, analysis and business decisions.","वित्तीय रिकॉर्ड, बजट, विश्लेषण और व्यावसायिक निर्णयों पर काम।","आर्थिक नोंदी, बजेट, विश्लेषण आणि व्यावसायिक निर्णयांशी संबंधित काम."],
    interests:[3,2], skills:[0,1,6], subjects:[0,8,9,10], activities:[6,9],
    reasons:["Interest in finance or business","Numerical and analytical confidence","Enjoys working with data"],
    path:["After Class 10: Commerce may be a useful option if it interests you.","After Class 12: explore B.Com, BBA Finance, economics or professional routes such as CA foundation, subject to current rules.","Compare course requirements and professional-body updates before applying."],
    next:["10वीं के बाद: रुचि हो तो कॉमर्स एक उपयोगी विकल्प हो सकता है।","12वीं के बाद: B.Com, BBA Finance, Economics या मौजूदा नियमों के अनुसार CA Foundation जैसे विकल्प देखें।","आवेदन से पहले कोर्स और प्रोफेशनल संस्थाओं के वर्तमान नियम जांचें।"],
    mr:["10वी नंतर: आवड असल्यास वाणिज्य शाखा उपयुक्त ठरू शकते.","12वी नंतर: B.Com, BBA Finance, Economics किंवा सध्याच्या नियमांनुसार CA Foundation सारखे पर्याय तपासा.","अर्ज करण्यापूर्वी अभ्यासक्रम आणि व्यावसायिक संस्थांचे सध्याचे नियम तपासा."]
  },
  {
    id:"education", icon:"📚", name:["Teaching / Education","शिक्षण / अध्यापन","शिक्षण / अध्यापन"],
    desc:["Helps others learn through teaching, training and educational content.","पढ़ाने, प्रशिक्षण और शैक्षिक सामग्री के जरिए दूसरों को सीखने में मदद।","अध्यापन, प्रशिक्षण आणि शैक्षणिक साहित्याद्वारे इतरांना शिकण्यास मदत."],
    interests:[4], skills:[2,3,5,8], subjects:[], activities:[2,3,8],
    reasons:["Interest in teaching and learning","Communication and teamwork","Enjoys explaining ideas"],
    path:["After Class 10: choose subjects you enjoy and may want to teach.","After Class 12: explore subject-related bachelor's degrees and recognised teacher education routes such as integrated teacher education programmes.","Check NCTE, university and state recruitment requirements for the role you want."],
    next:["10वीं के बाद: वे विषय चुनें जिन्हें आप आगे पढ़ना या पढ़ाना चाहते हैं।","12वीं के बाद: विषय से जुड़ी स्नातक डिग्री और मान्यता प्राप्त शिक्षक-शिक्षा कोर्स देखें।","लक्षित पद के लिए NCTE, विश्वविद्यालय और राज्य की भर्ती पात्रता जांचें।"],
    mr:["10वी नंतर: पुढे शिकायचे किंवा शिकवायचे असलेले विषय निवडा.","12वी नंतर: विषयाशी संबंधित पदवी आणि मान्यताप्राप्त शिक्षक-शिक्षण अभ्यासक्रम तपासा.","इच्छित पदासाठी NCTE, विद्यापीठ आणि राज्य भरती पात्रता तपासा."]
  },
  {
    id:"design", icon:"🎨", name:["Design / Creative Media","डिजाइन / क्रिएटिव मीडिया","डिझाइन / क्रिएटिव्ह मीडिया"],
    desc:["Creates visual communication, products, media or user experiences.","विजुअल कम्युनिकेशन, उत्पाद, मीडिया या डिजिटल अनुभव बनाना।","दृश्य संवाद, उत्पादने, मीडिया किंवा डिजिटल अनुभव तयार करणे."],
    interests:[5], skills:[3,2,6], subjects:[11], activities:[4,8],
    reasons:["Creative and design interest","Visual communication or storytelling","Enjoys making original work"],
    path:["After Class 10: build a portfolio through drawing, design or digital projects.","After Class 12: explore B.Des, communication design, animation, visual arts or media programmes.","Some institutes use entrance tests or portfolio reviews; check their current admission notices."],
    next:["10वीं के बाद: ड्रॉइंग, डिजाइन या डिजिटल प्रोजेक्ट से पोर्टफोलियो बनाएं।","12वीं के बाद: B.Des, Communication Design, Animation, Visual Arts या Media कोर्स देखें।","कुछ संस्थान प्रवेश परीक्षा या पोर्टफोलियो देखते हैं; वर्तमान प्रवेश सूचना जांचें।"],
    mr:["10वी नंतर: चित्रकला, डिझाइन किंवा डिजिटल प्रकल्पांद्वारे पोर्टफोलिओ तयार करा.","12वी नंतर: B.Des, Communication Design, Animation, Visual Arts किंवा Media अभ्यासक्रम तपासा.","काही संस्था प्रवेश परीक्षा किंवा पोर्टफोलिओ पाहतात; सध्याची प्रवेश सूचना तपासा."]
  },
  {
    id:"law", icon:"⚖️", name:["Law / Public Service","कानून / लोक सेवा","कायदा / सार्वजनिक सेवा"],
    desc:["Works with legal systems, policy, public administration or community needs.","कानूनी व्यवस्था, नीतियों, प्रशासन या सामुदायिक जरूरतों से जुड़ा कार्य।","कायदेशीर व्यवस्था, धोरण, प्रशासन किंवा समाजाच्या गरजांशी संबंधित काम."],
    interests:[6], skills:[0,2,5,8], subjects:[7,8], activities:[8,5],
    reasons:["Interest in law or public service","Communication and reasoning","Social science or community interest"],
    path:["After Class 10: explore social science, reading, writing and debate activities.","After Class 12: consider 5-year integrated law courses such as BA LL.B. or relevant undergraduate degrees followed by law, depending on the goal.","Check current university, entrance and Bar Council rules."],
    next:["10वीं के बाद: सामाजिक विज्ञान, पढ़ने-लिखने और वाद-विवाद गतिविधियों में भाग लें।","12वीं के बाद: लक्ष्य के अनुसार BA LL.B. जैसे 5-वर्षीय इंटीग्रेटेड लॉ कोर्स या स्नातक के बाद लॉ विकल्प देखें।","विश्वविद्यालय, प्रवेश परीक्षा और Bar Council के वर्तमान नियम जांचें।"],
    mr:["10वी नंतर: सामाजिक शास्त्रे, वाचन, लेखन आणि वादविवाद उपक्रमांचा अभ्यास करा.","12वी नंतर: उद्दिष्टानुसार BA LL.B. सारखा 5 वर्षांचा एकात्मिक कायदा अभ्यासक्रम किंवा पदवीनंतर कायद्याचा पर्याय तपासा.","विद्यापीठ, प्रवेश परीक्षा आणि Bar Council चे सध्याचे नियम तपासा."]
  },
  {
    id:"research", icon:"🔬", name:["Science / Research","विज्ञान / अनुसंधान","विज्ञान / संशोधन"],
    desc:["Investigates questions through experiments, observation and analysis.","प्रयोग, अवलोकन और विश्लेषण से सवालों की जांच करना।","प्रयोग, निरीक्षण आणि विश्लेषणाद्वारे प्रश्नांचा अभ्यास."],
    interests:[7], skills:[0,1,4,8], subjects:[1,2,3,4], activities:[0,7],
    reasons:["Science and research interest","Curiosity and analytical thinking","Enjoys experiments or investigation"],
    path:["After Class 10: choose a science pathway that fits your interests and subject strengths.","After Class 12: explore B.Sc. programmes and integrated science degrees; postgraduate study may be needed for research roles.","Check subject combinations and institute-specific admission criteria."],
    next:["10वीं के बाद: रुचि और विषयों के अनुसार विज्ञान की स्ट्रीम चुनें।","12वीं के बाद: B.Sc. और इंटीग्रेटेड साइंस डिग्री देखें; रिसर्च के लिए आगे की पढ़ाई जरूरी हो सकती है।","विषय संयोजन और संस्थान की पात्रता जांचें।"],
    mr:["10वी नंतर: आवडी आणि विषयांनुसार विज्ञान शाखा निवडा.","12वी नंतर: B.Sc. आणि एकात्मिक विज्ञान पदवी तपासा; संशोधनासाठी पुढील शिक्षण आवश्यक असू शकते.","विषय संयोजन आणि संस्थेची पात्रता तपासा."]
  },
  {
    id:"engineering", icon:"⚙️", name:["Engineering / Applied Technology","इंजीनियरिंग / एप्लाइड टेक्नोलॉजी","अभियांत्रिकी / उपयोजित तंत्रज्ञान"],
    desc:["Designs, tests and improves machines, structures, systems or technology.","मशीन, संरचना, सिस्टम या तकनीक को डिजाइन और बेहतर बनाना।","यंत्रे, रचना, प्रणाली किंवा तंत्रज्ञान तयार करणे आणि सुधारणे."],
    interests:[8,0], skills:[0,1,4,6,7], subjects:[0,1,3,4,5], activities:[1,0],
    reasons:["Interest in engineering or machines","Practical and analytical problem-solving","Mathematics or science interest"],
    path:["After Class 10: Science with Mathematics is a common route for many engineering degrees; vocational and diploma routes may also exist.","After Class 12: explore B.E. / B.Tech or recognised diploma-to-degree routes.","JEE and state or institute entrance requirements vary. Verify the current official admission brochure."],
    next:["10वीं के बाद: कई इंजीनियरिंग डिग्री के लिए गणित सहित विज्ञान एक सामान्य रास्ता है; डिप्लोमा विकल्प भी हो सकते हैं।","12वीं के बाद: B.E. / B.Tech या मान्यता प्राप्त डिप्लोमा-से-डिग्री विकल्प देखें।","JEE और राज्य/संस्थान की प्रवेश पात्रता अलग हो सकती है। आधिकारिक सूचना जांचें।"],
    mr:["10वी नंतर: अनेक अभियांत्रिकी पदव्यांसाठी गणितासह विज्ञान हा सामान्य मार्ग आहे; डिप्लोमा पर्यायही असू शकतात.","12वी नंतर: B.E. / B.Tech किंवा मान्यताप्राप्त डिप्लोमा-ते-पदवी पर्याय तपासा.","JEE आणि राज्य/संस्थेचे प्रवेश नियम वेगवेगळे असतात. अधिकृत माहिती तपासा."]
  },
  {
    id:"environment", icon:"🌱", name:["Environment / Agriculture","पर्यावरण / कृषि","पर्यावरण / शेती"],
    desc:["Works with ecosystems, food systems, sustainability or natural resources.","पर्यावरण, खाद्य प्रणाली, टिकाऊ विकास और प्राकृतिक संसाधनों से जुड़ा कार्य।","परिसंस्था, अन्नव्यवस्था, शाश्वतता किंवा नैसर्गिक साधनसंपत्तीशी संबंधित काम."],
    interests:[9,7], skills:[4,7,8], subjects:[1,2,7], activities:[7,1],
    reasons:["Environment or agriculture interest","Practical learning and observation","Science and nature curiosity"],
    path:["After Class 10: explore science, geography, environment and practical projects.","After Class 12: consider B.Sc. Agriculture, environmental science, forestry or related programmes.","Eligibility and subject requirements differ by university; check official prospectuses."],
    next:["10वीं के बाद: विज्ञान, भूगोल, पर्यावरण और व्यावहारिक प्रोजेक्ट आजमाएं।","12वीं के बाद: B.Sc. Agriculture, Environmental Science, Forestry या संबंधित कोर्स देखें।","विश्वविद्यालय के अनुसार पात्रता और विषय अलग हो सकते हैं; आधिकारिक विवरण जांचें।"],
    mr:["10वी नंतर: विज्ञान, भूगोल, पर्यावरण आणि प्रात्यक्षिक प्रकल्पांचा अभ्यास करा.","12वी नंतर: B.Sc. Agriculture, Environmental Science, Forestry किंवा संबंधित अभ्यासक्रम तपासा.","विद्यापीठानुसार पात्रता आणि विषय वेगळे असू शकतात; अधिकृत माहिती तपासा."]
  },
  {
    id:"psychology", icon:"🧠", name:["Psychology / Social Support","मनोविज्ञान / सामाजिक सहायता","मानसशास्त्र / सामाजिक सहाय्य"],
    desc:["Studies human behaviour and supports people, learning or communities.","मानव व्यवहार को समझना और लोगों, शिक्षा या समुदायों को सहयोग देना।","मानवी वर्तनाचा अभ्यास आणि व्यक्ती, शिक्षण किंवा समुदायांना मदत."],
    interests:[10,4], skills:[2,5,8], subjects:[7], activities:[2,3,8],
    reasons:["Interest in people and behaviour","Empathy, communication or listening","Education and social science interest"],
    path:["After Class 10: build reading, communication and social science foundations.","After Class 12: explore BA / B.Sc. Psychology or related degrees. Professional clinical roles require further recognised qualifications and regulation checks.","Check current professional requirements before choosing a specialised role."],
    next:["10वीं के बाद: पढ़ने, संवाद और सामाजिक विज्ञान की नींव मजबूत करें।","12वीं के बाद: BA / B.Sc. Psychology या संबंधित डिग्री देखें। Clinical roles के लिए आगे मान्यता प्राप्त योग्यता और नियम जरूरी हैं।","विशेषज्ञ भूमिका चुनने से पहले वर्तमान पेशेवर नियम जांचें।"],
    mr:["10वी नंतर: वाचन, संवाद आणि सामाजिक शास्त्रांचा पाया मजबूत करा.","12वी नंतर: BA / B.Sc. Psychology किंवा संबंधित पदवी तपासा. Clinical भूमिकांसाठी पुढील मान्यताप्राप्त पात्रता आणि नियम आवश्यक असतात.","विशेष भूमिका निवडण्यापूर्वी सध्याचे व्यावसायिक नियम तपासा."]
  },
  {
    id:"hospitality", icon:"🌍", name:["Hospitality / Travel / Tourism","हॉस्पिटैलिटी / यात्रा / पर्यटन","आतिथ्य / प्रवास / पर्यटन"],
    desc:["Organises guest experiences, travel services, events and hospitality operations.","मेहमानों के अनुभव, यात्रा सेवाएं, कार्यक्रम और हॉस्पिटैलिटी संचालन।","पाहुण्यांचे अनुभव, प्रवास सेवा, कार्यक्रम आणि आतिथ्य व्यवस्थापन."],
    interests:[11,2], skills:[2,3,5], subjects:[], activities:[2,5,8],
    reasons:["Interest in travel and hospitality","Communication and people skills","Enjoys organising activities"],
    path:["After Class 10: explore communication, languages and event activities.","After Class 12: consider hotel management, tourism, travel or event management programmes.","Compare recognised institutes, practical training and placement information."],
    next:["10वीं के बाद: संवाद, भाषाओं और कार्यक्रम गतिविधियों पर ध्यान दें।","12वीं के बाद: Hotel Management, Tourism, Travel या Event Management कोर्स देखें।","मान्यता प्राप्त संस्थान, प्रैक्टिकल ट्रेनिंग और प्लेसमेंट जानकारी की तुलना करें।"],
    mr:["10वी नंतर: संवाद, भाषा आणि कार्यक्रम उपक्रमांवर लक्ष द्या.","12वी नंतर: Hotel Management, Tourism, Travel किंवा Event Management अभ्यासक्रम तपासा.","मान्यताप्राप्त संस्था, प्रात्यक्षिक प्रशिक्षण आणि प्लेसमेंट माहितीची तुलना करा."]
  }
];

const steps = [
  { titleKey:"stepNames", fields:["class","dream"] },
  { titleKey:"stepNames", fields:["stream","marks","favorite","difficult"] },
  { titleKey:"stepNames", fields:["interest","activities"] },
  { titleKey:"stepNames", fields:["skills"] },
  { titleKey:"stepNames", fields:["style","study","environment"] },
  { titleKey:"stepNames", fields:["goal","sector","location","budget"] }
];

const optionKeys = {
  class:"classes", stream:"streams", marks:"marksList", favorite:"subjects",
  difficult:"subjects", interest:"interests", activities:"activities",
  style:"styles", study:"studyList", environment:"environments",
  goal:"goals", sector:"sectors", location:"locations", budget:"budgets"
};

const fieldTypes = {
  class:"select", stream:"select", marks:"select", favorite:"multi",
  difficult:"multi", interest:"multi", activities:"multi", skills:"skills",
  style:"radio", study:"radio", environment:"multi", goal:"multi",
  sector:"select", location:"select", budget:"select", dream:"text"
};

let lang = "hi";
let currentStep = 0;
let answers = {
  class:"", stream:"", marks:"", favorite:[], difficult:[],
  interest:[], activities:[], skills:{}, style:"", study:"",
  environment:[], goal:[], sector:"", location:"", budget:"", dream:""
};

const t = (key) => translations[lang][key] ?? translations.en[key] ?? key;
const valueLabel = (key, index) => t(optionKeys[key])[index] ?? "";
const escapeHTML = (value) => String(value).replace(/[&<>"']/g, c => ({
  "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"
}[c]));

function renderStaticText() {
  $("languageLabel").textContent = t("language");
  $("heroEyebrow").textContent = t("eyebrow");
  $("heroTitle").innerHTML = t("heroTitle");
  $("heroText").textContent = t("heroText");
  ["point1","point2","point3"].forEach((id,i) => $(id).textContent = t("points")[i]);
  $("privacyText").textContent = t("privacy");
  $("assessmentEyebrow").textContent = t("assessment");
  $("assessmentTitle").textContent = t("title");
  $("assessmentIntro").textContent = t("intro");
  $("prevBtn").textContent = t("back");
  $("nextBtn").textContent = currentStep === steps.length - 1 ? t("finish") : t("next");
  $("formHint").textContent = t("hint");
  $("resultsEyebrow").textContent = t("resultsEyebrow");
  $("resultsTitle").textContent = t("resultsTitle");
  $("resultsIntro").textContent = t("resultsIntro");
  $("downloadBtn").textContent = t("download");
  $("printBtn").textContent = t("print");
  $("restartBtn").textContent = t("restart");
  $("resourcesEyebrow").textContent = t("resources");
  $("resourcesTitle").textContent = t("resourcesTitle");
  $("resourceNcs").textContent = t("ncs");
  $("resourceNcert").textContent = t("ncert");
  $("resourceCbse").textContent = t("cbse");
  $("resourceSkill").textContent = t("skill");
  $("footerText").textContent = t("footer");
  $("disclaimer").textContent = t("disclaimer");
}

function fieldHTML(key) {
  const label = t(key);
  const type = fieldTypes[key];
  const optional = ["marks","difficult","sector","budget","dream"].includes(key)
    ? ` <small>(${t("optional")})</small>` : "";

  if (type === "text") {
    return `<div class="field full"><label for="${key}">${label}${optional}</label>
      <input id="${key}" type="text" maxlength="100" value="${escapeHTML(answers[key])}" placeholder="${escapeHTML(t("optional"))}">
      </div>`;
  }

  if (type === "skills") {
    const skillNames = t("skillNames");
    return `<div class="field full"><label>${label}</label>
      <div class="skill-list">${skillNames.map((name,i) => `
        <div class="skill-row">
          <span>${escapeHTML(name)}</span>
          <select data-skill="${i}" aria-label="${escapeHTML(name)}">
            <option value="0" ${answers.skills[i] === 0 ? "selected" : ""}>1 - ${t("skillLow")}</option>
            <option value="1" ${answers.skills[i] === 1 ? "selected" : ""}>2 - ${t("skillMid")}</option>
            <option value="2" ${answers.skills[i] === 2 ? "selected" : ""}>3 - ${t("skillHigh")}</option>
          </select>
        </div>`).join("")}</div></div>`;
  }

  const options = t(optionKeys[key]);
  if (type === "select" || type === "radio") {
    return `<div class="field"><label for="${key}">${label}${optional}</label>
      <select id="${key}">
        <option value="">${t("choose")}</option>
        ${options.map((o,i) => `<option value="${i}" ${String(answers[key]) === String(i) ? "selected" : ""}>${escapeHTML(o)}</option>`).join("")}
      </select></div>`;
  }

  const max = key === "activities" ? 5 : 20;
  return `<fieldset class="field full" style="border:0;padding:0">
    <legend>${label}${optional}</legend>
    <div class="choice-grid">
      ${options.map((o,i) => `
        <label class="choice">
          <input type="checkbox" data-key="${key}" value="${i}" ${answers[key].includes(i) ? "checked" : ""}>
          <span>${escapeHTML(o)}</span>
        </label>`).join("")}
    </div></fieldset>`;
}

function renderStep() {
  const step = steps[currentStep];
  $("stepCounter").textContent = `${currentStep + 1} / ${steps.length}`;
  $("progressBar").style.width = `${((currentStep + 1) / steps.length) * 100}%`;
  $("prevBtn").disabled = currentStep === 0;
  $("nextBtn").textContent = currentStep === steps.length - 1 ? t("finish") : t("next");

  const title = t("stepNames")[currentStep];
  $("stepContent").innerHTML = `
    <h3 class="section-title">${escapeHTML(title)}</h3>
    <p class="section-description">${escapeHTML(t("sectionDesc"))}</p>
    ${currentStep === 0 ? `<p class="section-description">ℹ️ ${escapeHTML(t("ageNote"))}</p>` : ""}
    <div class="field-grid">${step.fields.map(fieldHTML).join("")}</div>`;

  step.fields.forEach(key => {
    if (fieldTypes[key] === "select" || fieldTypes[key] === "radio") {
      $(key).addEventListener("change", e => {
        answers[key] = e.target.value === "" ? "" :
          (["class","stream","marks","sector","location","budget"].includes(key) ? e.target.value : Number(e.target.value));
      });
    }
    if (fieldTypes[key] === "text") {
      $(key).addEventListener("input", e => answers[key] = e.target.value.trim());
    }
  });

  document.querySelectorAll("[data-key]").forEach(input => {
    input.addEventListener("change", e => {
      const key = e.target.dataset.key;
      const value = Number(e.target.value);
      if (e.target.checked) {
        if (key === "activities" && answers[key].length >= 5) {
          e.target.checked = false;
          alert(lang === "en" ? "Please choose up to 5 activities." : lang === "mr" ? "कृपया जास्तीत जास्त 5 कृती निवडा." : "कृपया अधिकतम 5 गतिविधियां चुनें।");
          return;
        }
        if (!answers[key].includes(value)) answers[key].push(value);
      } else {
        answers[key] = answers[key].filter(v => v !== value);
      }
    });
  });

  document.querySelectorAll("[data-skill]").forEach(select => {
    select.addEventListener("change", e => {
      answers.skills[e.target.dataset.skill] = Number(e.target.value);
    });
  });
}

function validateStep() {
  const required = {
    0:["class"],
    1:["stream"],
    2:["interest"],
    3:["skills"],
    4:["style","study","environment"],
    5:["goal"]
  }[currentStep];

  const valid = required.every(key => {
    if (key === "skills") return Object.keys(answers.skills).length === 9;
    if (Array.isArray(answers[key])) return answers[key].length > 0;
    return answers[key] !== "";
  });

  if (!valid) {
    alert(t("selectAtLeast"));
    return false;
  }
  return true;
}

function getCareerScore(career) {
  let score = 0;
  let max = 0;
  const reasons = [];
  const interestOverlap = career.interests.filter(i => answers.interest.includes(i)).length;
  score += interestOverlap * 5;
  max += career.interests.length * 5;
  if (interestOverlap) reasons.push(career.reasons[0]);

  const skillMap = career.skills;
  const skillTotal = skillMap.reduce((sum,i) => sum + (answers.skills[i] ?? 0), 0);
  score += skillTotal * 2;
  max += skillMap.length * 4;
  if (skillTotal >= skillMap.length * 1.4) reasons.push(career.reasons[1]);

  const subjectOverlap = career.subjects.filter(i => answers.favorite.includes(i)).length;
  score += subjectOverlap * 3;
  max += Math.max(1, career.subjects.length) * 3;
  if (subjectOverlap) reasons.push(career.reasons[2]);

  // Activity signals: a small supporting contribution, not a decisive factor.
  const activityOverlap = career.activities.filter(i => answers.activities.includes(i)).length;
  score += activityOverlap * 2;
  max += career.activities.length * 2;

  // Preferences are intentionally a modest influence.
  const goalMap = {
    tech:[6,1], health:[0,2], business:[4,2], finance:[2,5],
    education:[0,3], design:[3,1], law:[7,0], research:[1,6],
    engineering:[1,6], environment:[0,1], psychology:[0,5], hospitality:[3,4]
  };
  const goalHits = (goalMap[career.id] || []).filter(i => answers.goal.includes(i)).length;
  score += goalHits * 2;
  max += 4;

  const percent = max ? Math.round((score / max) * 100) : 0;
  return { ...career, score:Math.min(99, percent), reasons };
}

function localizeCareer(career) {
  const idx = lang === "hi" ? 1 : lang === "mr" ? 2 : 0;
  return {
    ...career,
    displayName:career.name[idx],
    displayDesc:career.desc[idx],
    displayPath:career.next[idx]
  };
}

function buildResults() {
  const ranked = careerData.map(getCareerScore).sort((a,b) => b.score - a.score).slice(0,5);
  const localized = ranked.map(localizeCareer);
  const className = answers.class === "" ? t("noAnswer") : t("classes")[Number(answers.class)];
  const streamName = answers.stream === "" ? t("noAnswer") : t("streams")[Number(answers.stream)];

  $("profileSummary").innerHTML = `
    <h3>${t("profile")}</h3>
    <p><strong>${t("classLabel")}:</strong> ${escapeHTML(className)} &nbsp; | &nbsp;
    <strong>${t("streamLabel")}:</strong> ${escapeHTML(streamName)}</p>
    <p><strong>${t("interestsLabel")}:</strong> ${answers.interest.map(i => escapeHTML(valueLabel("interest",i))).join(", ")}</p>
    <p><strong>${t("subjectLabel")}:</strong> ${answers.favorite.length ? answers.favorite.map(i => escapeHTML(valueLabel("favorite",i))).join(", ") : t("noAnswer")}</p>
    <div class="profile-tags">${answers.goal.map(i => `<span class="tag">${escapeHTML(valueLabel("goal",i))}</span>`).join("")}</div>`;

  $("careerResults").innerHTML = localized.map((career,index) => {
    const reasons = career.reasons.length
      ? career.reasons.map(r => `<li>${escapeHTML(r)}</li>`).join("")
      : `<li>${escapeHTML(t("notEnough"))}</li>`;
    return `<article class="career-card">
      <div class="career-top">
        <h3>${index + 1}. ${career.icon} ${escapeHTML(career.displayName)}</h3>
        <span class="score">${career.score}% ${escapeHTML(t("match"))}</span>
      </div>
      <p>${escapeHTML(career.displayDesc)}</p>
      <div class="score-track"><span style="width:${career.score}%"></span></div>
      <strong>${escapeHTML(t("why"))}</strong>
      <ul class="match-reasons">${reasons}</ul>
      <p><strong>${escapeHTML(t("pathway"))}:</strong> ${escapeHTML(career.displayPath[0])}</p>
    </article>`;
  }).join("");

  const skillNames = t("skillNames");
  const skillValues = skillNames.map((name,i) => ({name,value:answers.skills[i] ?? 0}));
  const strong = skillValues.filter(s => s.value === 2).map(s => s.name);
  const developing = skillValues.filter(s => s.value < 2).map(s => s.name);

  $("skillsAnalysis").innerHTML = `
    <div class="analysis-box"><h3>💪 ${t("strengths")}</h3>
      <ul>${(strong.length ? strong : [t("notEnough")]).map(s => `<li>${escapeHTML(s)}</li>`).join("")}</ul>
    </div>
    <div class="analysis-box"><h3>🎯 ${t("improve")}</h3>
      <ul>${developing.map(s => `<li>${escapeHTML(s)}</li>`).join("")}</ul>
    </div>`;

  const pathwaysHTML = localized.map((career,index) => `
    <div class="pathway-item">
      <strong>${index+1}. ${career.icon} ${escapeHTML(career.displayName)}</strong>
      <p>${escapeHTML(career.displayPath[0])}</p>
      <p>${escapeHTML(career.displayPath[1])}</p>
      <p>${escapeHTML(career.displayPath[2])}</p>
    </div>`).join("");

  $("pathways").innerHTML = `
    <h3>${t("pathway")} – Top 5</h3>
    ${pathwaysHTML}
    <div class="pathway-item">
      <strong>🔎 ${lang === "en" ? "Check official information" : lang === "mr" ? "अधिकृत माहिती तपासा" : "आधिकारिक जानकारी जांचें"}</strong>
      <p><a href="https://www.ncs.gov.in/" target="_blank" rel="noopener">National Career Service</a> ·
      <a href="https://www.ncert.nic.in/CareerGuide.php?ln=en" target="_blank" rel="noopener">NCERT Career Guide</a> ·
      <a href="https://www.cbse.gov.in/" target="_blank" rel="noopener">CBSE</a></p>
    </div>`;

  $("results").hidden = false;
  $("assessment").hidden = true;
  window.scrollTo({top:$("results").offsetTop - 20, behavior:"smooth"});
  window.currentCareerReport = makeReportText(localized, className, streamName, strong, developing);
}

function makeReportText(careers, className, streamName, strong, developing) {
  const lines = [
    t("reportTitle"),
    "========================================",
    `${t("classLabel")}: ${className}`,
    `${t("streamLabel")}: ${streamName}`,
    `${t("interestsLabel")}: ${answers.interest.map(i => valueLabel("interest",i)).join(", ")}`,
    `${t("subjectLabel")}: ${answers.favorite.map(i => valueLabel("favorite",i)).join(", ")}`,
    "",
    `${t("resultsTitle")}:`,
    ...careers.map((c,i) => `${i+1}. ${c.displayName} - ${c.score}% ${t("match")}\n${c.displayDesc}\n${t("pathway")}: ${c.displayPath.join(" ")}`),
    "",
    `${t("strengths")}: ${strong.join(", ") || t("noAnswer")}`,
    `${t("improve")}: ${developing.join(", ") || t("noAnswer")}`,
    "",
    t("disclaimer"),
    "",
    "Official resources: https://www.ncs.gov.in/ | https://www.ncert.nic.in/CareerGuide.php?ln=en | https://www.cbse.gov.in/"
  ];
  return lines.join("\n");
}

$("nextBtn").addEventListener("click", () => {
  if (!validateStep()) return;
  if (currentStep < steps.length - 1) {
    currentStep++;
    renderStaticText();
    renderStep();
  } else {
    buildResults();
  }
});

$("prevBtn").addEventListener("click", () => {
  if (currentStep > 0) {
    currentStep--;
    renderStaticText();
    renderStep();
  }
});

$("languageSelect").addEventListener("change", e => {
  lang = e.target.value;
  renderStaticText();
  renderStep();
  if (!$("results").hidden) {
    // Keep the completed answers and regenerate the report in the chosen language.
    buildResults();
  }
});

$("downloadBtn").addEventListener("click", () => {
  const content = window.currentCareerReport || "";
  const blob = new Blob(["\uFEFF" + content], {type:"text/plain;charset=utf-8"});
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "Career-Compass-Report.txt";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
});

$("printBtn").addEventListener("click", () => window.print());

$("restartBtn").addEventListener("click", () => {
  answers = {
    class:"", stream:"", marks:"", favorite:[], difficult:[],
    interest:[], activities:[], skills:{}, style:"", study:"",
    environment:[], goal:[], sector:"", location:"", budget:"", dream:""
  };
  currentStep = 0;
  $("results").hidden = true;
  $("assessment").hidden = false;
  renderStaticText();
  renderStep();
  window.scrollTo({top:$("assessment").offsetTop - 20, behavior:"smooth"});
});

renderStaticText();
renderStep();

const careerPathways = {
  software: {
    title: "Software Developer",
    duration: "3–4 years (degree)",
    courses: [
      "B.Tech Computer Science",
      "BCA",
      "B.Sc Computer Science"
    ],
    steps: [
      {
        title: "Complete Class 12",
        detail: "Complete Class 12. Mathematics and Computer Science can be useful. Check each college's eligibility rules."
      },
      {
        title: "Choose a Degree",
        detail: "Choose B.Tech CSE, BCA or B.Sc Computer Science. Duration is usually 3–4 years depending on the programme."
      },
      {
        title: "Learn Programming",
        detail: "Learn Python, Java, C++, HTML, CSS and JavaScript."
      },
      {
        title: "Build Projects",
        detail: "Create websites, applications and small software projects."
      },
      {
        title: "Develop Job Skills",
        detail: "Practise problem-solving, databases, Git, communication and interview skills."
      },
      {
        title: "Apply for Opportunities",
        detail: "Apply for internships and suitable entry-level developer roles."
      }
    ],
    skills: ["Programming", "Problem Solving", "Web Development", "Databases"],
    roles: ["Software Developer", "Web Developer", "Junior Programmer"]
  }
};

function showCareerPathway(careerKey) {
  const career = careerPathways[careerKey];
  const container = document.getElementById("pathwayContent");

  if (!container) return;

  if (!career) {
    container.innerHTML =
      "<p>Detailed career pathway is being prepared for this career.</p>";
    return;
  }

  container.innerHTML = `
    <h3>${career.title}</h3>

    <div class="path-meta">
      <div>
        <strong>Study Duration</strong>
        <p>${career.duration}</p>
      </div>
      <div>
        <strong>Suggested Courses</strong>
        <p>${career.courses.join("<br>")}</p>
      </div>
    </div>

    <h3>Step-by-Step Roadmap</h3>

    ${career.steps.map((step, index) => `
      <div class="path-step">
        <h3>Step ${index + 1}: ${step.title}</h3>
        <p>${step.detail}</p>
      </div>
    `).join("")}

    <h3>Important Skills</h3>
    <p>${career.skills.join(" • ")}</p>

    <h3>Possible Job Roles</h3>
    <p>${career.roles.join(" • ")}</p>

    <p class="path-note">
      This is educational career guidance, not a job or salary
      guarantee. Admission rules, course duration and job outcomes
      vary by institution, skills, experience and market conditions.
    </p>
  `;
}

const careerFlowcharts = {
  software: [
    ["Class 12", "Complete your 12th standard"],
    ["Choose a Course", "B.Tech CSE / BCA / B.Sc Computer Science"],
    ["College Education", "Study programming and computer science"],
    ["Learn Skills", "Python, Java, HTML, CSS, JavaScript"],
    ["Build Projects", "Create websites, apps and software"],
    ["Internship", "Gain practical experience"],
    ["Job Preparation", "Prepare resume and interviews"],
    ["Career", "Software Developer / Web Developer"]
  ]
};

function showCareerFlowchart(careerKey) {
  const container = document.getElementById("flowchartContainer");
  const content = document.getElementById("flowchartContent");

  if (!container || !content) return;

  const steps = careerFlowcharts[careerKey];

  if (!steps) {
    content.innerHTML =
      "<p>Flowchart for this career is coming soon.</p>";
    container.hidden = false;
    container.scrollIntoView({ behavior: "smooth" });
    return;
  }

  content.innerHTML = steps.map((step, index) => `
    <div class="flow-node">
      <strong>${index + 1}. ${step[0]}</strong>
      <p>${step[1]}</p>
    </div>
    ${index !== steps.length - 1
      ? '<div class="flow-arrow">↓</div>'
      : ''}
  `).join("");

  container.hidden = false;
  container.scrollIntoView({ behavior: "smooth" });
}

document.getElementById("flowchartBtn")
  ?.addEventListener("click", function () {
    showCareerFlowchart("software");
  });

